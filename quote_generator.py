import tkinter as tk
from tkinter import messagebox, simpledialog, filedialog, ttk
import random
import json
import os

# --- Предопределённые цитаты
QUOTES = [
    {"text": "Будь собой; все остальные роли уже заняты.", "author": "Оскар Уайльд", "topic": "Мотивация"},
    {"text": "Если не можешь объяснить это просто, ты сам этого не понимаешь.", "author": "Альберт Эйнштейн", "topic": "Образование"},
    {"text": "Делай сегодня то, чего другие не хотят, чтобы завтра получить то, чего другие не могут.", "author": "Неизвестен", "topic": "Мотивация"},
    {"text": "Время — это то, чего мы хотим больше всего, но тратим хуже всего.", "author": "Уильям Пенн", "topic": "Жизнь"},
    {"text": "Ваше время ограничено, не тратьте его, живя чужой жизнью.", "author": "Стив Джобс", "topic": "Жизнь"},
]


HISTORY_FILE = "history.json"

class QuoteGenerator:
    def __init__(self, master):
        self.master = master
        self.master.title("Генератор случайных цитат")
        self.history = []
        self.filtered_history = []
        self.load_history()

        # --- GUI элементы
        self.label = tk.Label(master, text="", font=("Arial", 14), wraplength=400, justify="center")
        self.label.pack(pady=10)

        self.author_label = tk.Label(master, text="", font=("Arial", 10))
        self.author_label.pack()

        btn_frame = tk.Frame(master)
        btn_frame.pack(pady=5)

        self.gen_btn = tk.Button(btn_frame, text="Сгенерировать цитату", command=self.generate_quote)
        self.gen_btn.pack(side=tk.LEFT, padx=5)

        self.add_btn = tk.Button(btn_frame, text="Добавить свою цитату", command=self.add_quote)
        self.add_btn.pack(side=tk.LEFT, padx=5)

        filter_frame = tk.Frame(master)
        filter_frame.pack(pady=5)

        tk.Label(filter_frame, text="Фильтр по автору:").pack(side=tk.LEFT)
        self.author_entry = tk.Entry(filter_frame, width=15)
        self.author_entry.pack(side=tk.LEFT, padx=5)
        tk.Label(filter_frame, text="Тема:").pack(side=tk.LEFT)
        self.topic_entry = tk.Entry(filter_frame, width=15)
        self.topic_entry.pack(side=tk.LEFT, padx=5)

        self.filter_btn = tk.Button(filter_frame, text="Фильтровать", command=self.apply_filter)
        self.filter_btn.pack(side=tk.LEFT, padx=5)
        self.reset_btn = tk.Button(filter_frame, text="Сбросить", command=self.reset_filter)
        self.reset_btn.pack(side=tk.LEFT, padx=5)

        # История
        self.history_box = tk.Listbox(master, width=75, height=8)
        self.history_box.pack(pady=8)
        self.update_history_box()

        # Сохранение/загрузка
        hl_frame = tk.Frame(master)
        hl_frame.pack(pady=3)
        save_btn = tk.Button(hl_frame, text="Сохранить историю", command=self.save_history)
        save_btn.pack(side=tk.LEFT, padx=5)
        load_btn = tk.Button(hl_frame, text="Загрузить историю", command=self.load_history)
        load_btn.pack(side=tk.LEFT, padx=5)

    def generate_quote(self):
        quote = random.choice(QUOTES)
        text = quote["text"]
        author = quote.get("author", "Неизвестен")
        topic = quote.get("topic", "")

        self.label.config(text=text)
        self.author_label.config(text=f"Автор: {author} / Тема: {topic}")

        self.history.append(quote)
        self.update_history_box()
        self.save_history(auto=True)

    def add_quote(self):
        text = simpledialog.askstring("Добавить цитату", "Текст цитаты:")
        if not text or not text.strip():
            messagebox.showwarning("Ошибка", "Текст цитаты не может быть пустым!")
            return
        author = simpledialog.askstring("Добавить цитату", "Автор:")
        if not author or not author.strip():
            messagebox.showwarning("Ошибка", "Автор не может быть пустым!")
            return
        topic = simpledialog.askstring("Добавить цитату", "Тема:")
        if not topic or not topic.strip():
            messagebox.showwarning("Ошибка", "Тема не может быть пустой!")
            return

        quote = {"text": text, "author": author, "topic": topic}
        QUOTES.append(quote)
        self.history.append(quote)
        self.label.config(text=text)
        self.author_label.config(text=f"Автор: {author} / Тема: {topic}")
        self.update_history_box()
        self.save_history(auto=True)

    def update_history_box(self):
        box = self.history_box
        box.delete(0, tk.END)
        items = self.filtered_history if self.filtered_history else self.history
        for q in items:
            box.insert(tk.END, f'"{q["text"]}" — {q["author"]} [{q["topic"]}]')

    def apply_filter(self):
        author = self.author_entry.get().strip().lower()
        topic = self.topic_entry.get().strip().lower()
        self.filtered_history = [
            q for q in self.history if
            (author in q["author"].lower() if author else True) and
            (topic in q["topic"].lower() if topic else True)
        ]
        self.update_history_box()

    def reset_filter(self):
        self.filtered_history = []
        self.update_history_box()
        self.author_entry.delete(0, tk.END)
        self.topic_entry.delete(0, tk.END)

    def save_history(self, auto=False):
        try:
            with open(HISTORY_FILE, "w", encoding="utf-8") as f:
                json.dump(self.history, f, ensure_ascii=False, indent=2)
            if not auto:
                messagebox.showinfo("Сохранение", "История сохранена!")
        except Exception as e:
            messagebox.showerror("Ошибка сохранения", str(e))

    def load_history(self):
        if os.path.exists(HISTORY_FILE):
            try:
                with open(HISTORY_FILE, "r", encoding="utf-8") as f:
                    self.history = json.load(f)
                self.update_history_box()
            except Exception:
                self.history = []
        else:
            self.history = []

if __name__ == "__main__":
    root = tk.Tk()
    app = QuoteGenerator(root)
    root.mainloop()
