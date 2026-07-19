import tkinter as tk
import pandas as pd
from sklearn.tree import DecisionTreeClassifier

# Load dataset
data = pd.read_csv("student_data.csv")

X = data[["Hours", "Attendance"]]
y = data["Result"]

model = DecisionTreeClassifier()
model.fit(X, y)

# Function
def predict():
    h = int(entry_hours.get())
    a = int(entry_attendance.get())

    result = model.predict([[h, a]])

    label_result.config(text="Result: " + result[0])

# Window
window = tk.Tk()
window.title("AI Student Predictor")
window.geometry("400x300")

# Labels
tk.Label(window, text="Study Hours").pack()
entry_hours = tk.Entry(window)
entry_hours.pack()

tk.Label(window, text="Attendance").pack()
entry_attendance = tk.Entry(window)
entry_attendance.pack()

# Button
tk.Button(window, text="Predict Result", command=predict).pack()

# Result
label_result = tk.Label(window, text="")
label_result.pack()

window.mainloop()