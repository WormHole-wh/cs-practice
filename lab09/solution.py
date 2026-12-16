import numpy as np


def make_hours() -> list[int]:
    return list(np.arange(0, 22, 3))


def vector_report(values: list[float]) -> dict:
    return {'third': values[2],
            'last': values[-1],
            'middle': values[len(values)//4:-len(values)//4],
            'every_second': values[::2],
            'reversed': values[::-1]}


def change_vector(values: list[float]) -> list[float]:
    res = values.copy()
    res[1:4] = 99
    res[::2] = -1
    return res


def cap_above(values: list[float], limit: float) -> list[float]:
    pass


def celsius_to_fahrenheit(values: list[float]) -> list[float]:
    pass