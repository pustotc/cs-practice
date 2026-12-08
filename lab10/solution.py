import numpy as np

def make_table(rows, columns):
    return np.arange(rows*columns).reshape(rows,columns).tolist()

def rectangle(matrix, row_start, row_stop, column_start, column_stop):
    arr = np.array(matrix)
    return arr[row_start:row_stop,column_start:column_stop].tolist()

def replace_rectangle(matrix, row_start, row_stop, column_start, column_stop, value):
    arr = np.array(matrix)
    arr[row_start:row_stop,column_start:column_stop] = value
    return arr.tolist()

def matrix_vector_product(matrix, vector):
    result = np.array(matrix) @ np.array(vector)
    return result.tolist()

def matrix_multiply(left, right):
    result = np.array(left) @ np.array(right)
    return result.tolist()

def transpose_matrix(matrix):
    return np.array(matrix).T.tolist()

def solve_system(matrix, vector):
    x = np.linalg.solve(np.array(matrix,dtype=float), np.array(vector))
    return np.round(x,6).tolist()

def tensor_channel_mean(tensor):
    result = np.array(tensor, dtype=float).mean(axis=-1)
    return result.tolist()

def point_distance(first, second):
    dist = np.linalg.norm(np.array(first) - np.array(second))
    return round(float(dist),6)
