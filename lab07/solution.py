import numpy as np


def reshape_rows(values, width):
    data = np.asarray(values, dtype=float)
    if width <= 0 or data.size % width != 0:
        return []
    return [[round(float(x), 6) for x in row] for row in data.reshape(-1, width)]


def block(matrix, rows, columns):
    data = np.asarray(matrix, dtype=float)
    if data.size == 0:
        return []
    piece = data[np.ix_(rows, columns)]
    return [[round(float(x), 6) for x in row] for row in piece]


def column_means(matrix):
    data = np.asarray(matrix, dtype=float)
    if data.size == 0:
        return []
    return [round(float(mean), 6) for mean in data.mean(axis=0)]


def column_range(matrix, column):
    data = np.asarray(matrix, dtype=float)
    if data.size == 0:
        return 0.0
    values = data[:, column]
    return round(float(values.max() - values.min()), 6)
