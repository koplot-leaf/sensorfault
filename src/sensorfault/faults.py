"""정상 데이터에 고장을 일으키는 함수들. 원본은 바꾸지 않고 새 리스트를 돌려준다."""
import random


def drift(data, rate=0.01):
    """드리프트: 시간이 갈수록 값이 서서히 틀어진다."""
    return [round(v + rate * i, 3) for i, v in enumerate(data)]


def stuck(data, start):
    """멈춤: start 번째부터 값이 하나로 고정된다."""
    result = list(data)
    for i in range(start, len(result)):
        result[i] = data[start]
    return result


def dropout(data, prob=0.05, seed=None):
    """결측: 통신이 끊긴 것처럼 일부 값이 None(빈 값)이 된다."""
    rng = random.Random(seed)
    return [None if rng.random() < prob else v for v in data]


def inject_spike(data, index, value):
    """스파이크: index 위치의 값이 갑자기 value로 튄다."""
    result = list(data)
    result[index] = value
    return result

def saturate(data, max_value, min_value=None):
    """포화: 측정 범위를 넘는 값이 한계값에서 잘린다."""
    result = []
    for v in data:
        if v is not None and v > max_value:
            v = max_value
        if v is not None and min_value is not None and v < min_value:
            v = min_value
        result.append(v)
    return result


def quantize(data, step=0.5):
    """양자화: 낮은 ADC 해상도처럼 값이 step 단위로 뭉툭해진다."""
    return [None if v is None else round(round(v / step) * step, 3) for v in data]