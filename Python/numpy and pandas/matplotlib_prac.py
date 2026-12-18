import matplotlib.pyplot as plt
import numpy as np

students = np.array(['charu','bharat','swara','ashish','rohan'])
marks = np.array([
    [78,85,94,82],
    [89,35,96,79],
    [63,65,28,69],
    [56,38,71,63],
    [86,69,76,89]
])
subjects = ['python','dsa','adbms','nt']

#calculate subject wise avg
sub_avg = marks.mean(axis=0)

#calculate student wise avg
std_avg = marks.mean(axis=1)

print('subject wise avg:',sub_avg)
print('student wise avg:',std_avg)

# #1. line graph = subject wise avg
# plt.plot(
#     subjects,
#     sub_avg,
#     color = 'orange',
#     marker = '*',
#     linestyle = '-',
#     linewidth = 2,
#     markersize = 8
# )
# plt.title("subject wise avg")
# plt.xlabel("subjects")
# plt.ylabel("avg marks")
# plt.ylim(0,100)
# plt.grid(True)
# plt.show()

# #2. Bar chart - student wise avg
# plt.bar(
#     students,
#     std_avg,
#     color = ['orange','blue','green','pink','red']
# )
# plt.title('student wise avg')
# plt.xlabel('students')
# plt.ylabel('avg marks')
# plt.ylim(0,100)
# plt.grid(axis='y')
# plt.show()

# #multiple line plots
# plt.plot(subjects, marks[0], marker='o',label='charu')
# plt.plot(subjects, marks[1], marker='s',label='bharat')
# plt.plot(subjects, marks[2], marker='^',label='swara')
# plt.plot(subjects, marks[3], marker='d',label='ashish')
# plt.plot(subjects, marks[4], marker='d',label='rohan')
# plt.title('subject wise student performance')
# plt.xlabel('subjects')
# plt.ylabel('marks')
# plt.legend()
# plt.grid(True)
# plt.show()

# #scatter plot - student performance
# plt.scatter(
#     sub_avg,
#     sub_avg[:4],
#     color='orange',
#     s = 100
# )
# plt.title('scatter plot')
# plt.xlabel('subject average')
# plt.ylabel('student average')
# plt.grid(True)
# plt.show()

# #scatter plot 2
# study_hrs = np.array([1,2,3,4,5,6,7])
# study_marks = np.array([40,78,56,85,60,96,74])
# plt.scatter(study_hrs, study_marks, color='green')
# plt.title('study hrs vs marks')
# plt.xlabel('study hrs')
# plt.ylabel('marks')
# plt.grid(True)
# plt.show()

# #histogram
# all_marks = marks.flatten()
# plt.hist(
#     all_marks,
#     bins = 5,
#     color = 'skyblue',
#     edgecolor='black'
# )
# plt.title('distribution of student marks')
# plt.xlabel('Marks')
# plt.ylabel('Frequency')
# plt.show()
