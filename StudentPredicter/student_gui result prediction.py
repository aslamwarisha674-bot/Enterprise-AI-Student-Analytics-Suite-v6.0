import tkinter as tk
import pandas as pd
from sklearn.tree import DecisionTreeClassifier

# Load dataset
data = pd.read_csv("student_data.csv")

X = data[["Hours", "Attendance"]]
y = data["Result"]

model = DecisionTreeClassifier()
model.fit(X, y)

# Predict function
def predict():
    h = int(entry_hours.get())
    a = int(entry_attendance.get())

    result = model.predict([[h, a]])

    label_result.config(text="Result: " + result[0])

# Window
window = tk.Tk()
window.title("AI Student Predictor")
window.geometry("420x450")
window.config(bg="#1e1e2f")

# Title
title = tk.Label(
    window,
    text="Student AI Predictor",
    font=("Arial", 18, "bold"),
    bg="#1e1e2f",
    fg="white"
)
title.pack(pady=20)

# Hours
tk.Label(
    window,
    text="Study Hours",
    bg="#1e1e2f",
    fg="white"
).pack()

entry_hours = tk.Entry(window, font=("Arial", 12))
entry_hours.pack(pady=5)

# Attendance
tk.Label(
    window,
    text="Attendance %",
    bg="#1e1e2f",
    fg="white"
).pack()

entry_attendance = tk.Entry(window, font=("Arial", 12))
entry_attendance.pack(pady=5)

# Button
tk.Button(
    window,
    text="Predict Result",
    command=predict,
    bg="#6c5ce7",
    fg="white",
    font=("Arial", 12),
    width=20
).pack(pady=20)

# Result label
label_result = tk.Label(
    window,
    text="",
    font=("Arial", 14, "bold"),
    bg="#1e1e2f",
    fg="#00ffcc"
)
label_result.pack(pady=10)

window.mainloop()