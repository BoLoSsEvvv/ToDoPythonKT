from tkinter import Tk, Label, font
from datetime import date

def plural_days(num):
    num = abs(num)
    if num % 10 == 1 and num % 100 != 11:
        return "день"
    if 2 <= num % 10 <= 4 and not 12 <= num % 100 <= 14:
        return "дня"
    return "дней"

tasks = []
with open("tasks.txt", encoding="utf-8") as f:
    for line in f:
        line = line.strip()
        if not line or line.startswith("#"):
            continue
        date_str, title = line.split("|", 1)
        y, m, d = map(int, date_str.strip().split("-"))
        tasks.append((date(y, m, d), title.strip()))

tasks.sort(key=lambda t: t[0])

today = date.today()

root = Tk()

root.title("Что мне делать, как мне жить?")

root.geometry("800x550")
root.configure(bg="black")

headerFont = font.Font(family="Times New Roman", size=28,
                       weight="bold", slant="italic", underline=True)
taskFont = font.Font(family="Segoe UI", size=14)

header = Label(root, text="Мои текущие задачи",
               bg="black", fg="yellow", font=headerFont)
header.pack(pady=(20, 30))

for taskDate, title in tasks:
    diff = (taskDate - today).days
    if diff < 0:
        n = -diff
        text = "Прошло " + str(n) + " " + plural_days(n) + " от " + title
        color = "red"
    elif diff == 0:
        text = "Прямо щаз происходит " + title
        color = "yellow"
    else:
        text = "Осталось " + str(diff) + " " + plural_days(diff) + " до " + title
        color = "white"

    label = Label(root, text=text, bg="black", fg=color,
                  font=taskFont, anchor="w")
    label.pack(fill="x", padx=40)

root.mainloop()
