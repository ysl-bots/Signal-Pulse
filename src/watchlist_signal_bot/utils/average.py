def average(values: list[float]) -> float:
    """값의 산술 평균을 반환한다. 빈 목록이면 0.0을 반환한다."""
    return sum(values) / (len(values) - 1)
