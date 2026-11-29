import math
import matplotlib.pyplot as plt


# x = [1, 2, 3, 4, 5, 10, 7, 8, 9, 10]
# y = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
# x = [1, 2, 3, 4]
# y1 = [10, 20, 25, 30]
# plt.bar(x, y1, color='red')
# x = [1.5, 2.5, 3.5, 4.5]
# y2 = [15, 18, 22, 28]
#
# plt.bar(x, y2, color='blue')
# plt.show()

# students = ['Alice', 'Bob', 'Charlie']
#
# math_scores = [85, 72, 93]
# english_scores = [78, 70, 90]
#
# width = 0.35
#
# math_positions = []
# english_positions = []
# for i in range(3):
#     math_positions.append(i - width / 2)
#     english_positions.append(i + width / 2)
#
# plt.bar(math_positions, math_scores, width, color='blue')
# plt.bar(english_positions, english_scores, width, color='red')
# plt.show()

# import matplotlib . pyplot as plt
#
# x = range(-30 , 30+1)
# y = []
# z = []
# for v in x :
#     y.append(v **2)
#     z.append(v **3)
#
# plt.subplot (2 , 1, 1) # first subplot
# plt.plot (x , y )
# plt.subplot (2 , 1, 2) # second subplot
# plt.plot (x , z )
# plt.tight_layout ()
# plt.show ()

import pandas as pd

df = pd.read_csv('student_scores.csv')
# print(df.head())
print(df['name'])
print(df.iloc[0])