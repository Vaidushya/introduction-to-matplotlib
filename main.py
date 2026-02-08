import matplotlib.pyplot as plt

# student data
student_name = ["Sanjay", "Rahul", "Karan", "Wasim", "Ajay", "Sartaj", "Priya"]
student_marks = [85, 90, 78, 92, 88, 76, 95]

mark_perc = []
for x in student_marks:
    res = (x / 50) * 100
    mark_perc.append(res)

print(mark_perc)

# line chart
def mark_line_chart():
    plt.plot(student_name, student_marks)
    plt.title("Student marks graph")
    plt.xlabel("Student Names")
    plt.ylabel("Student Marks")
    plt.show()

mark_line_chart()

def percentage_bar_chart():
    plt.bar(student_name, mark_perc)
    plt.title("Student' Percentage graph")
    plt.xlabel("Student Names")
    plt.ylabel("Student Percentage")
    plt.show()

percentage_bar_chart()
