import numpy as np


def make_hours() -> list[int]:
    return np.arange(0, 22, 3).tolist()


def vector_report(values: list[float]) -> dict:
    values = np.asarray(values)
    return {'third': values[2],
            'last': values[-1],
            'middle': values[len(values)//4:-len(values)//4],
            'every_second': values[::2],
            'reversed': values[::-1]}


def change_vector(values: list[float]) -> list[float]:
    res = np.asarray(values).copy()
    res[1:4] = 99
    res[::2] = -1
    return res.tolist()


def cap_above(values: list[float], limit: float) -> list[float]:
    res = np.asarray(values).copy()
    res[res > limit] = limit
    return  res.tolist()


def celsius_to_fahrenheit(values: list[float]) -> list[float]:
    res = np.asarray(values)
    res = res * 9 / 5 + 32
    return res.tolist()
