import numpy as np


# задание 1
hours = np.arange(0, 22, 3)
line = np.linspace(0, 1, 5)
zeros = np.zeros(6, dtype=int)
unknown_table = np.full((2, 3), -1)
identity = np.eye(3)


# задание 2
print(hours[2])
print(hours[-1])
print(hours[2:6])
print(hours[::2])
print(hours[::-1])


# задание 3
temperatures = np.array([
    [12, 14, 13, 15],
    [11, 13, 16, 17],
    [10, 12, 15, 18],
])

print(temperatures.shape)
print(temperatures.ndim)
print(temperatures.size)
print(temperatures[1, 2])
print(temperatures[0, :])
print(temperatures[:, -1])
print(temperatures[:2, 1:])
print(temperatures[:2, 1:3])


# задание 4
matrix = np.arange(1, 26).reshape(5, 5)

q1 = matrix[:3, :]
print(q1)
print(q1.shape)
q2 = matrix[-2:, :]
print(q2)
print(q2.shape)
q3 = matrix[:, :2]
print(q3)
print(q3.shape)
q4 = matrix[1:4, 2:5]
print(q4)
print(q4.shape)
q5 = matrix[-2:, -2:]
print(q5)
print(q5.shape)


# задание 5
changed_hours = hours.copy()
changed_hours[2:5] = 99
changed_hours[::2] = -1
print(changed_hours)
print(hours)
# .copy() необходим, чтобы переменной changed_hours обозначить именно копию массива hours, а не ссылку на тот же массив

changed_matrix = matrix.copy()
changed_matrix[1, :] = 0
changed_matrix[:, -1] = -1
changed_matrix[1:4, 1:4] = 100
print(changed_matrix)
print(matrix)


# задание 6
numbers = np.arange(0, 12)
table = numbers.reshape(3, 4)
transposed = table.T
print(numbers.shape)
print(table.shape)
print(transposed.shape)
# reshape(5, 3) не работает, потому что 5*3=15, а элементов 12