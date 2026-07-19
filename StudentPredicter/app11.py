import tkinter as tk
from tkinter import messagebox, ttk
import pandas as pd
import numpy as np
from sklearn.tree import DecisionTreeClassifier
import matplotlib.pyplot as plt
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg

# --- AUTOMATIC DATASET ENHANCER (Safe & Stable) ---
try:
    data = pd.read_csv("student_data.csv")
    if 'Quizzes' not in data.columns or 'Assignments' not in data.columns:
        np.random.seed(42)
        n_rows = len(data)
        data['Quizzes'] = np.random.randint(40, 100, n_rows)
        data['Assignments'] = np.random.randint(2, 11, n_rows)
        new_results = []
        for h, a, q, asg in zip(data['Hours'], data['Attendance'], data['Quizzes'], data['Assignments']):
            score = (h * 1.5) + (a * 0.3) + (q * 0.4) + (asg * 2.5)
            new_results.append("Pass" if score >= 65 else "Fail")
        data['Result'] = new_results
        data.to_csv("student_data.csv", index=False)
except FileNotFoundError:
    np.random.seed(42)
    hours = np.random.randint(1, 10, 300)
    attendance = np.random.randint(55, 100, 300)
    quizzes = np.random.randint(40, 100, 300)
    assignments = np.random.randint(2, 11, 300)
    results = ["Pass" if ((h * 1.5) + (a * 0.3) + (q * 0.4) + (asg * 2.5)) >= 65 else "Fail" 
               for h, a, q, asg in zip(hours, attendance, quizzes, assignments)]
    data = pd.DataFrame({"Hours": hours, "Attendance": attendance, "Quizzes": quizzes, "Assignments": assignments, "Result": results})
    data.to_csv("student_data.csv", index=False)

# Train Model
X = data[["Hours", "Attendance", "Quizzes", "Assignments"]]
y = data["Result"]
model = DecisionTreeClassifier(max_depth=4)
model.fit(X, y)

last_prediction = {}

# --- MAIN WINDOW SETUP ---
window = tk.Tk()
window.title("Enterprise AI Student Analytics Suite v6.0")
window.geometry("1150x780")
window.config(bg="#1a1d24")  # Deep Charcoal Sleek Background

# Styling Tabs
style = ttk.Style()
style.theme_use("clam")
style.configure("TNotebook", background="#1a1d24", borderwidth=0)
style.configure("TNotebook.Tab", background="#28303d", foreground="#a0aec0", padding=[22, 8], font=("Helvetica", 11, "bold"))
style.map("TNotebook.Tab", background=[("selected", "#4f46e5")], foreground=[("selected", "white")])
style.configure("Custom.Horizontal.TProgressbar", troughcolor='#e2e8f0', background='#10b981', thickness=16)

notebook = ttk.Notebook(window)
notebook.pack(fill=tk.BOTH, expand=True)

screen1 = tk.Frame(notebook, bg="#1a1d24")
screen2 = tk.Frame(notebook, bg="#1a1d24")
screen3 = tk.Frame(notebook, bg="#1a1d24")

notebook.add(screen1, text="  🔮 Academic Predictor  ")
notebook.add(screen2, text="  📈 Performance Insights Dashboard  ")
notebook.add(screen3, text="  📋 Student Database Records  ")

# ----------------------------------------------------
# SCREEN 1: PREDICTOR FORM (With Live Image Embedding)
# ----------------------------------------------------
# Hum image ko Screen 1 ke pooray background par lagayenge
try:
    bg_image = tk.PhotoImage(file="background.png") # Yeh image folder me hona zaroori ha!
    bg_label = tk.Label(screen1, image=bg_image)
    bg_label.place(x=0, y=0, relwidth=1, relheight=1)
except Exception as e:
    # Agar image nahi milti to default color lag jayega aur error terminal me show hoga
    print("Background image status: Not found, using premium solid color. Details:", e)

main_container = tk.Frame(screen1, bg="") # Image ke upar float karne ke liye transparent container
main_container.place(relx=0.5, rely=0.5, anchor="center")

title = tk.Label(main_container, text="📊 Student AI Performance Predictor", font=("Helvetica", 24, "bold"), bg="#1a1d24", fg="#ffffff")
title.pack(pady=15)

form_frame = tk.Frame(main_container, bg="#ffffff", padx=45, pady=30, bd=0)
form_frame.pack(ipadx=15, ipady=10)

# Modern Inputs Layout
tk.Label(form_frame, text="Daily Study Hours (1 - 10):", bg="#ffffff", fg="#1e293b", font=("Helvetica", 11, "bold")).pack(anchor="w", pady=2)
entry_hours = tk.Entry(form_frame, font=("Helvetica", 12), bg="#f1f5f9", fg="#1e293b", highlightbackground="#cbd5e1", highlightthickness=1, bd=0)
entry_hours.pack(fill=tk.X, pady=6, ipady=5)

tk.Label(form_frame, text="Attendance Percentage (0 - 100%):", bg="#ffffff", fg="#1e293b", font=("Helvetica", 11, "bold")).pack(anchor="w", pady=2)
entry_attendance = tk.Entry(form_frame, font=("Helvetica", 12), bg="#f1f5f9", fg="#1e293b", highlightbackground="#cbd5e1", highlightthickness=1, bd=0)
entry_attendance.pack(fill=tk.X, pady=6, ipady=5)

tk.Label(form_frame, text="Average Quiz Marks (0 - 100):", bg="#ffffff", fg="#1e293b", font=("Helvetica", 11, "bold")).pack(anchor="w", pady=2)
entry_quizzes = tk.Entry(form_frame, font=("Helvetica", 12), bg="#f1f5f9", fg="#1e293b", highlightbackground="#cbd5e1", highlightthickness=1, bd=0)
entry_quizzes.pack(fill=tk.X, pady=6, ipady=5)

tk.Label(form_frame, text="Assignments Completed (0 - 10):", bg="#ffffff", fg="#1e293b", font=("Helvetica", 11, "bold")).pack(anchor="w", pady=2)
entry_assignments = tk.Entry(form_frame, font=("Helvetica", 12), bg="#f1f5f9", fg="#1e293b", highlightbackground="#cbd5e1", highlightthickness=1, bd=0)
entry_assignments.pack(fill=tk.X, pady=6, ipady=5)

def export_report():
    if not last_prediction: return
    filename = "Student_AI_Analysis_Report.txt"
    with open(filename, "w") as f:
        f.write("=========================================\nSTUDENT AI PERFORMANCE REPORT\n=========================================\n")
        f.write(f"Study Hours: {last_prediction['hours']} hrs/day\nAttendance: {last_prediction['attendance']}%\n")
        f.write(f"Quiz Average: {last_prediction['quizzes']} Marks\nAssignments: {last_prediction['assignments']}/10\n")
        f.write(f"AI PREDICTED STATUS: {last_prediction['result']}\nSuccess Score: {last_prediction['score']:.2f}%\n")
    messagebox.showinfo("Success", f"Report saved as '{filename}'!")

def predict():
    global last_prediction
    try:
        h = float(entry_hours.get().strip())
        atten = float(entry_attendance.get().strip())
        quiz = float(entry_quizzes.get().strip())
        asg = float(entry_assignments.get().strip())
        
        if not (0 <= h <= 24) or not (0 <= atten <= 100) or not (0 <= quiz <= 100) or not (0 <= asg <= 10):
            messagebox.showwarning("Range Error", "Inputs limits ke andar enter karein!")
            return

        pred = model.predict([[h, atten, quiz, asg]])[0]
        success_score = min(max((h * 1.5) + (atten * 0.3) + (quiz * 0.4) + (asg * 2.5), 10), 100)
        
        last_prediction = {'hours': h, 'attendance': atten, 'quizzes': quiz, 'assignments': asg, 'result': pred, 'score': success_score}

        progress_bar['value'] = success_score
        if pred == "Pass":
            label_result.config(text=f"Prediction: {pred} 🎉", fg="#10b981")
            style.configure("Custom.Horizontal.TProgressbar", background='#10b981')
        else:
            label_result.config(text=f"Prediction: {pred} ❌", fg="#ef4444")
            style.configure("Custom.Horizontal.TProgressbar", background='#ef4444')
            
        lbl_percentage.config(text=f"Estimated Success Index: {success_score:.1f}%", fg="#1e293b")
        btn_report.config(state=tk.NORMAL)
        update_graphs(quiz, atten)
    except ValueError:
        messagebox.showerror("Type Error", "Valid numbers likhein!")

btn_predict = tk.Button(form_frame, text="Run AI Analytics", command=predict, bg="#4f46e5", fg="white", font=("Helvetica", 12, "bold"), bd=0, pady=10, cursor="hand2", activebackground="#3b33c8", activeforeground="white")
btn_predict.pack(fill=tk.X, pady=12)

meter_frame = tk.Frame(form_frame, bg="#ffffff")
meter_frame.pack(fill=tk.X, pady=5)
lbl_percentage = tk.Label(meter_frame, text="Estimated Success Index: 0%", font=("Helvetica", 10, "bold"), bg="#ffffff", fg="#64748b")
lbl_percentage.pack(anchor="w")
progress_bar = ttk.Progressbar(meter_frame, style="Custom.Horizontal.TProgressbar", orient="horizontal", mode="determinate", length=200)
progress_bar.pack(fill=tk.X, pady=5)

label_result = tk.Label(form_frame, text="Status: Ready for Analysis", font=("Helvetica", 12, "italic"), bg="#ffffff", fg="#64748b")
label_result.pack(pady=5)
btn_report = tk.Button(form_frame, text="📥 Download Student Report Card", command=export_report, bg="#0d9488", fg="white", font=("Helvetica", 10, "bold"), bd=0, pady=8, state=tk.DISABLED, cursor="hand2", activebackground="#0f766e", activeforeground="white")
btn_report.pack(fill=tk.X, pady=5)


# ----------------------------------------------------
# SCREEN 2: LIVE ANALYTICS + PREMIUM WHITE KPI CARDS
# ----------------------------------------------------
stats_frame = tk.Frame(screen2, bg="#1a1d24")
stats_frame.pack(fill=tk.X, padx=20, pady=15)

def create_card(parent, title, value, color):
    card = tk.Frame(parent, bg="#ffffff", bd=0)
    card.pack(side=tk.LEFT, fill=tk.BOTH, expand=True, padx=10, ipady=4)
    tk.Label(card, text=title, font=("Helvetica", 9, "bold"), bg="#ffffff", fg="#64748b").pack(pady=6)
    tk.Label(card, text=value, font=("Helvetica", 18, "bold"), bg="#ffffff", fg=color).pack(pady=4)

total_students = len(data)
avg_atten = f"{data['Attendance'].mean():.1f}%"
pass_rate = f"{(data['Result'].value_counts(normalize=True).get('Pass', 0) * 100):.1f}%"

create_card(stats_frame, "📊 TOTAL DIRECTORY RECORDS", str(total_students), "#2563eb")
create_card(stats_frame, "📈 AVERAGE ATTENDANCE", str(avg_atten), "#0d9488")
create_card(stats_frame, "🏆 GLOBAL AI PASS RATE", str(pass_rate), "#16a34a")

graph_container = tk.Frame(screen2, bg="#1a1d24")
graph_container.pack(fill=tk.BOTH, expand=True, padx=20, pady=10)

fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(11, 4.5), dpi=95)
fig.patch.set_facecolor('#1a1d24')

def update_graphs(current_quiz=None, current_atten=None):
    ax1.clear()
    ax2.clear()
    ax1.set_facecolor('#ffffff')
    ax2.set_facecolor('#ffffff')
    
    colors = data['Result'].map({'Pass': '#10b981', 'Fail': '#ef4444'})
    ax1.scatter(data['Quizzes'], data['Attendance'], c=colors, alpha=0.5, s=25)
    if current_quiz is not None and current_atten is not None:
        ax1.scatter(current_quiz, current_atten, c='#f59e0b', edgecolors='#1e293b', s=200, marker='*', label='Current Student')
        ax1.legend(facecolor='#ffffff', edgecolor='#cbd5e1', labelcolor='#1e293b')
        
    ax1.set_title("Quiz Marks vs Attendance Impact", color="#ffffff", fontdict={'weight':'bold', 'size':12}, pad=12)
    ax1.set_xlabel("Quiz Average", color="#a0aec0")
    ax1.set_ylabel("Attendance %", color="#a0aec0")
    ax1.tick_params(colors='#a0aec0', labelsize=9)
    ax1.grid(True, linestyle='--', alpha=0.2, color='#cbd5e1')
    
    features = ['Hours', 'Attendance', 'Quizzes', 'Assignments']
    importances = model.feature_importances_
    ax2.barh(features, importances, color=['#3b82f6', '#6366f1', '#f97316', '#14b8a6'], height=0.5)
    ax2.set_title("AI Feature Importance Weights", color="#ffffff", fontdict={'weight':'bold', 'size':12}, pad=12)
    ax2.tick_params(colors='#a0aec0', labelsize=9)
    ax2.xaxis.grid(True, linestyle='--', alpha=0.2, color='#cbd5e1')
    
    ax1.title.set_color('white')
    ax2.title.set_color('white')
    canvas.draw()

canvas = FigureCanvasTkAgg(fig, master=graph_container)
canvas.get_tk_widget().pack(fill=tk.BOTH, expand=True)
update_graphs()


# ----------------------------------------------------
# SCREEN 3: DATASET VIEWER (Clean Executive Table)
# ----------------------------------------------------
table_frame = tk.Frame(screen3, bg="#1a1d24", padx=20, pady=20)
table_frame.pack(fill=tk.BOTH, expand=True)

search_bar_frame = tk.Frame(table_frame, bg="#1a1d24")
search_bar_frame.pack(fill=tk.X, pady=10)

lbl_table = tk.Label(search_bar_frame, text="📋 Academic Records Directory", font=("Helvetica", 16, "bold"), bg="#1a1d24", fg="#ffffff")
lbl_table.pack(side=tk.LEFT)

tk.Label(search_bar_frame, text="Filter Status (Pass/Fail):", bg="#1a1d24", fg="#a0aec0", font=("Helvetica", 10, "bold")).pack(side=tk.RIGHT, padx=5)
search_entry = tk.Entry(search_bar_frame, font=("Helvetica", 11), bg="#28303d", fg="white", highlightbackground="#4f46e5", highlightthickness=1, bd=0, width=15, insertbackground="white")
search_entry.pack(side=tk.RIGHT, padx=5, ipady=3)

def filter_table(*args):
    query = search_entry.get().strip().lower()
    for row in tree.get_children():
        tree.delete(row)
    for index, row in data.iterrows():
        if query == "" or query in row["Result"].lower():
            tree.insert("", tk.END, values=(int(row["Hours"]), int(row["Attendance"]), int(row["Quizzes"]), int(row["Assignments"]), row["Result"]))

search_entry.bind("<KeyRelease>", filter_table)

# Modern Slate Table Configuration
style.configure("Treeview", background="#ffffff", foreground="#1e293b", fieldbackground="#ffffff", rowheight=26, font=("Helvetica", 10))
style.map("Treeview", background=[("selected", "#4f46e5")], foreground=[("selected", "white")])
scroll = ttk.Scrollbar(table_frame)
scroll.pack(side=tk.RIGHT, fill=tk.Y)

cols = ("Hours", "Attendance", "Quizzes", "Assignments", "Result")
tree = ttk.Treeview(table_frame, columns=cols, show="headings", yscrollcommand=scroll.set)
scroll.config(command=tree.yview)
tree.heading("Hours", text="Study Hours")
tree.heading("Attendance", text="Attendance (%)")
tree.heading("Quizzes", text="Quiz Average")
tree.heading("Assignments", text="Assignments Comp.")
tree.heading("Result", text="Final Status")

for col in cols:
    tree.column(col, anchor="center", width=150)

filter_table()
tree.pack(fill=tk.BOTH, expand=True)

window.mainloop()