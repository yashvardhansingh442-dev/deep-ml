def calculate_matrix_mean(matrix: list[list[float]], mode: str) -> list[float]:
    if mode not in ("row", "column"):
        raise ValueError("mode must be 'row' or 'column'")
    lines = matrix if mode == "row" else zip(*matrix)
    return [sum(line) / len(line) for line in lines]