import pandas as pd
import numpy as np

# Random seed for reproducibility
np.random.seed(42)
n_students = 300 # Data barha diya taake model mazeed accurate ho

# Feature generation
hours = np.random.randint(1, 10, n_students)                      # Daily Study Hours
attendance = np.random.randint(55, 100, n_students)                 # Attendance %
quizzes = np.random.randint(40, 100, n_students)                   # Quiz Avg Marks (0-100)
assignments = np.random.randint(2, 11, n_students)                 # Assignments Completed (0-10)

# Realistic Logic for Result (Pass/Fail)
result = []
for h, a, q, asg in zip(hours, attendance, quizzes, assignments):
    # Weighted score calculation
    score = (h * 1.5) + (a * 0.3) + (q * 0.4) + (asg * 2.5)
    if score >= 65:  # Passing threshold
        result.append("Pass")
    else:
        result.append("Fail")

# DataFrame create karein
df = pd.DataFrame({
    "Hours": hours,
    "Attendance": attendance,
    "Quizzes": quizzes,
    "Assignments": assignments,
    "Result": result
})

# Save to CSV
df.to_csv("student_data.csv", index=False)
print("🎯 Enhanced student_data.csv successfully created with 4 features!")