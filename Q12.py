import matplotlib.pyplot as plt

# Create lists
subjects = ["Maths", "Science", "English", "History", "Computer"]
marks = [85, 78, 88, 70, 92]

# Create figure
plt.figure(figsize=(12, 5))

# 🔹 Pie Chart
plt.subplot(1, 2, 1)
plt.pie(marks, labels=subjects, autopct='%1.1f%%', colors=['red','blue','green','orange','purple'])
plt.title("Marks Distribution (Pie Chart)")

# 🔹 Bar Chart
plt.subplot(1, 2, 2)
plt.bar(subjects, marks, color='skyblue')
plt.title("Marks by Subject (Bar Chart)")
plt.xlabel("Subjects")
plt.ylabel("Marks")

# Show plots
plt.tight_layout()
plt.show()