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

