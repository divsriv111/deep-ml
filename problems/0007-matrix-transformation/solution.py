import numpy as np
import math

def transform_matrix(A: list[list[int|float]], T: list[list[int|float]], S: list[list[int|float]]) -> list[list[int|float]]:
    arr_A = np.array(A, dtype=float)
    arr_T = np.array(T, dtype=float)
    arr_S = np.array(S, dtype=float)

    if math.isclose(np.linalg.det(arr_T), 0.0, abs_tol=1e-12) or math.isclose(np.linalg.det(arr_S), 0.0, abs_tol=1e-12):
        return [[-1]]

    # Compute T^(-1) * A * S and convert back to a standard Python list
    transformed_matrix = np.linalg.inv(arr_T) @ arr_A @ arr_S
    return transformed_matrix.tolist()