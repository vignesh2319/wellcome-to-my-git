import numpy as np
# # v1 = [1, 2, 3]
# # v2 = [9, 8, 7]
# # summ = np.add(v1, v2)
# # print(summ)

# # a1 = ([1, 2, 3], [4, 5, 6])
# # a2 = [10, 10, 10]
# # result = np.add(a1, a2)
# # print(result)


# import random
# a = np.random.randint(100, size=(4, 3))
# b = np. random.randint(100, size=3)
# c = np.random.randint(100, size=(2, 3))
# d = np.random.randint(100, size=(1, 3))
# e = np.random.randint (100, size=(3, 1))
# f = np.random.randint(100, size=(1, 4))
# g = np.random.randint(100, size=(3, 3))
# h = np.random.randint(100, size=3)
# print(a)
# print(b)
# print(c)
# print(d)
# print(e)
# print(f)
# print(g)
# print(h)
# # print(a + b)
# # # print(a + c)...
# # print(a + d)
# # # print(a + e)...
# # # print(a + f)...
# # # print(a + g)....
# # print(a + h)
# print(h + b)



import math
# number = int(input("Enter your number you want to find its squarRoot: "))
# print(f"The squarRoot of {number} is {math.sqrt(number)}")

# all_points = [[1, 2], [3, 4], [5,6]]
# cantral_point = [7,8]
# diff = np.subtract(all_points, cantral_point)
# print(diff)
# sq = np.square(diff)
# print("--------")
# print(sq)
# summ = np.sum(sq, axis=1)
# print("--------")
# print(summ)
# dist = np.sqrt(summ)
# print("--------")
# print(dist)


# score = np.array([20, 60, 30, 60, 50])
# passed = score >= 60
# print(passed)


# data = [10, 20, 30, 40, 50]
# mean = np.mean(data)
# print(mean)


# matrix = np.array([[1, 2, 3, 4],
#                    [5, 6, 7, 8],
#                    [9, 10, 11, 12]])
# print(matrix[1:, 1:3])




# matrix = np.array( [
# [1, 2, 3, 4],
# [5,6,7,8],
# [9, 10, 11, 12],
# [11, 22, 1, 2]
# ])

# print(matrix[2:, 0:3])

# Grade matrix: students x subjects
grades = np.array([
[85, 92, 78,88], #Alice
[76,84,90, 82], # Bob
[95, 89, 85,91]]) # Charlie

students =[1,2]
subjects =[1,3]
print(grades[np.ix_(students, subjects)])