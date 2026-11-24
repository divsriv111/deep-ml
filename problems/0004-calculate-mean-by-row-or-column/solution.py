def calculate_row_mean(matrix: list[list[float]]) -> list[float]:
    res = []
    for row in matrix:
        res.append(sum(row) / len(row))
    return res

def calculate_col_mean(matrix: list[list[float]]) -> list[float]:
    num_rows = len(matrix)
    num_cols = len(matrix[0])
    
    res = [0.0] * num_cols
    for row_idx in range(num_rows):
        for col_idx in range(num_cols):
            res[col_idx] += matrix[row_idx][col_idx]
            
    return [col_sum / num_rows for col_sum in res]

def calculate_matrix_mean(matrix: list[list[float]], mode: str) -> list[float]:
    if not matrix or not matrix[0]:
        return []

    if mode.lower() == 'column':
        return calculate_col_mean(matrix)
    else:
        return calculate_row_mean(matrix)