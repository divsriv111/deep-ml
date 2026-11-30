import numpy as np

def matrixmul(a:list[list[int|float]],
              b:list[list[int|float]])-> list[list[int|float]]:
    if not a or not b or not a[0] or not b[0]:
        return [[-1]]
    if any(len(row) != len(a[0]) for row in a) or any(len(row) != len(b[0]) for row in b):
        return [[-1]]
    if len(a[0]) != len(b):
        return [[-1]]

    return (np.array(a) @ np.array(b)).tolist()