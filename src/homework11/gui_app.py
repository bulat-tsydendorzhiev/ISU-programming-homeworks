import os
import threading
import tkinter as tk
from tkinter import messagebox
from dotenv import load_dotenv
from homework11.weather_service import get_weather


load_dotenv()


def main() -> None:
    api_key = os.getenv("OPENWEATHER_API_KEY")
    root = tk.Tk()
    if not api_key:
        root.withdraw()
        messagebox.showerror("Ошибка", "API ключ не найден в файле .env.")
        return

    bg = "#8888c8"
    input_bg = "#7676b8"
    border = "#6363a6"
    btn_bg = "#3b3b6d"
    btn_hover = "#2e2e57"

    root.title("Погодная программа")
    root.geometry("600x450")
    root.configure(bg=bg)

    def fetch_worker(city: str) -> None:
        report = get_weather(city, api_key)
        root.after(0, lambda: (
            result_label.config(text=report),
            search_btn.config(state="normal", text="Получить"),
        ))

    def on_search(_=None) -> None:
        city = city_entry.get().strip()
        if not city:
            messagebox.showwarning("Внимание", "Название города не может быть пустым.")
            return

        search_btn.config(state="disabled", text="Загрузка...")
        threading.Thread(target=fetch_worker, args=(city,), daemon=True).start()

    box = tk.Frame(root, bg=bg)
    box.place(relx=0.5, rely=0.5, anchor="center")

    tk.Label(box, text="☀   Погодная программа", font=("Segoe UI", 12, "bold"), bg=bg, fg="#ffffff").pack(pady=(0, 14))
    tk.Label(box, text="Введите город", font=("Segoe UI", 9, "bold"), bg=bg, fg="#eef0ff", anchor="w").pack(fill="x", pady=(0, 4))

    city_entry = tk.Entry(
        box, font=("Segoe UI", 12), width=36, bg=input_bg, fg="#ffffff",
        insertbackground="#ffffff", relief="flat", bd=8,
        highlightbackground=border, highlightcolor="#ffffff", highlightthickness=1,
    )
    city_entry.pack(fill="x")
    city_entry.focus()
    city_entry.bind("<Return>", on_search)

    result_label = tk.Label(box, text="", font=("Segoe UI", 11), bg=bg, fg="#ffffff", justify="center")
    result_label.pack(pady=(14, 10))

    search_btn = tk.Button(
        box, text="Получить", font=("Segoe UI", 10, "bold"), bg=btn_bg, fg="#ffffff",
        activebackground=btn_hover, activeforeground="#ffffff", relief="flat",
        padx=22, pady=7, cursor="hand2", command=on_search,
    )
    search_btn.pack()

    root.mainloop()


if __name__ == "__main__":
    main()
