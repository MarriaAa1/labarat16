from tkinter import *

def calc_norm():
    try:
        weight = float(weight_entry.get())
        height = float(height_entry.get())
        age = float(age_entry.get())

        result = 10 * weight + 6.25 * height - 5 * age + 5

        result_label.config(text=f"Норма калорий: {int(result)} ккал")

    except:
        result_label.config(text="Введите корректные числа!")

root = Tk()
root.title("Калькулятор калорий")
root.geometry("350x350")
root.config(bg="lightblue")

title = Label(root, text="Калькулятор нормы калорий", bg="lightblue", font=("Arial", 12, "bold"))
title.pack(pady=10)

# вес
weight_entry = Entry(root, width=25)
weight_entry.pack(pady=5)
weight_entry.insert(0, "Вес (кг)")

# рост
height_entry = Entry(root, width=25)
height_entry.pack(pady=5)
height_entry.insert(0, "Рост (см)")

# возраст
age_entry = Entry(root, width=25)
age_entry.pack(pady=5)
age_entry.insert(0, "Возраст")

# кнопка
btn = Button(root, text="Рассчитать", command=calc_norm)
btn.pack(pady=10)

# результат
result_label = Label(root, text="", bg="lightblue", font=("Arial", 12))
result_label.pack(pady=10)

root.mainloop()