import matplotlib.pyplot as plt

subjects = ['Maths', 'Science', 'English', 'Computers', 'History']
marks = [78, 85, 72, 95, 68]

average = sum(marks) / len(marks)
print('Abhishek marks:', marks)
print('Average marks:', average)

plt.plot(subjects, marks, color='blue', marker='o', linestyle='dashed', linewidth=2)
plt.title('Abhishek Marks - Line Graph')
plt.xlabel('Subject')
plt.ylabel('Marks')
plt.grid(True)
plt.ylim(0, 100)
plt.show()

plt.bar(subjects, marks, color='orange')
plt.title('Abhishek Marks - Bar Graph')
plt.xlabel('Subject')
plt.ylabel('Marks')
plt.ylim(0, 100)
plt.show()

names = subjects + ['Average']
values = marks + [average]

plt.bar(names, values, color='green')
plt.title('Marks and Average Marks')
plt.xlabel('Subject')
plt.ylabel('Marks')
plt.ylim(0, 100)
plt.show()
