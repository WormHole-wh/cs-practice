import numpy as np


def make_table(rows: int, columns: int) -> list[list[int]]:
    res = np.arange(rows * columns).reshape(rows, columns)
    return res.tolist()


def rectangle(matrix: list[list[float]], row_start: int, row_stop: int,
              column_start: int, column_stop: int) -> list[list[float]]:
    res = np.asarray(matrix)
    return res[row_start:row_stop, column_start:column_stop].tolist()


def replace_rectangle(matrix: list[list[float]], row_start: int, row_stop: int,
                      column_start: int, column_stop: int, value: float) -> list[list[float]]:
    arr = np.asarray(matrix).copy()
    arr[row_start:row_stop, column_start:column_stop] = value
    return arr.tolist()


def matrix_vector_product(matrix: list[list[float]], vector: list[float]) -> list[float]:
    A = np.asarray(matrix)
    b = np.asarray(vector)
    return (A @ b).tolist()


def matrix_multiply(left: list[list[float]], right: list[list[float]]) -> list[list[float]]:
    A = np.asarray(left)
    B = np.asarray(right)
    return (A @ B).tolist()


def transpose_matrix(matrix: list[list[float]]) -> list[list[float]]:
    res = np.asarray(matrix)
    return res.T.tolist()


def solve_system(matrix: list[list[float]], vector: list[float]) -> list[float]:
    A = np.asarray(matrix)
    b = np.asarray(vector)
    res = np.linalg.solve(A, b)
    return np.round(res, 6).tolist()


def tensor_channel_mean(tensor: list) -> list:
    res = np.asarray(tensor)
    return res.mean(axis=-1).tolist()


def point_distance(first: list[float], second: list[float]) -> float:
    a = np.asarray(first)
    b = np.asarray(second)
    return round(float(np.linalg.norm(a - b)), 6)
