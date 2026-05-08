import tkinter as tk
import json

DATA_FILE = "trainings.json"
trainings = []


def load_data():
    global trainings
    try:
        with open(DATA_FILE, "r", encoding="utf-8") as f:
            trainings = json.load(f)
    except:
        trainings = []


def save_data():
    with open(DATA_FILE, "w", encoding="utf-8") as f:
        json.dump(trainings, f, ensure_ascii=False)


def refresh_list():
    listbox.delete(0, tk.END)
    query = filter_entry.get().lower()
    for item in trainings:
        if query in item['type'].lower() or query in item['date']:
            info = f"{item['date']} | {item['type']} | {item['duration']} мин"
            listbox.insert(tk.END, info)


def add_training():
    d = date_entry.get()
    t = type_entry.get().strip()
    dur = dur_entry.get()

    date_parts = d.split('.')
    is_date_valid = len(date_parts) == 3 and all(p.isdigit() for p in date_parts)


    is_dur_valid = dur.isdigit() and int(dur) > 0

    if is_date_valid and t and is_dur_valid:
        trainings.append({"date": d, "type": t, "duration": dur})
        save_data()
        refresh_list()
        type_entry.delete(0, tk.END)
        dur_entry.delete(0, tk.END)
    else:
        print("Ошибка ввода данных")


def reset_filter():
    filter_entry.delete(0, tk.END)
    refresh_list()


window = tk.Tk()
window.title("Training Planner")
window.geometry("400x500")

tk.Label(window, text="Дата (ДД.ММ.ГГГГ):").pack()
date_entry = tk.Entry(window)
date_entry.insert(0, "15.05.2024")
date_entry.pack()

tk.Label(window, text="Тип тренировки:").pack()
type_entry = tk.Entry(window)
type_entry.pack()

tk.Label(window, text="Длительность (мин):").pack()
dur_entry = tk.Entry(window)
dur_entry.pack()

tk.Button(window, text="Добавить тренировку", command=add_training).pack(pady=5)

tk.Label(window, text="Поиск по дате или типу:").pack(pady=(10, 0))
filter_entry = tk.Entry(window)
filter_entry.pack()

f_frame = tk.Frame(window)
f_frame.pack()
tk.Button(f_frame, text="Найти", command=refresh_list).pack(side="left")
tk.Button(f_frame, text="Сбросить", command=reset_filter).pack(side="left")

listbox = tk.Listbox(window, width=45)
listbox.pack(pady=10)

load_data()
refresh_list()
window.mainloop()