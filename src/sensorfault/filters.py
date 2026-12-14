"""고장 난 데이터를 정리하는 함수들"""


def moving_average(data, size=3):
    """이동평균: 최근 size개 값의 평균으로 노이즈를 줄인다. None은 건너뛴다."""
    result = []
    for i in range(len(data)):
        window = data[max(0, i - size + 1): i + 1]
        window = [v for v in window if v is not None]
        result.append(round(sum(window) / len(window), 3) if window else None)
    return result


def remove_outliers(data, limit=3.0):
    """이상치 제거: 평균에서 표준편차 limit배 넘게 벗어난 값을 None으로 바꾼다."""
    values = [v for v in data if v is not None]
    mean = sum(values) / len(values)
    std = (sum((v - mean) ** 2 for v in values) / len(values)) ** 0.5
    return [None if v is not None and abs(v - mean) > limit * std else v for v in data]