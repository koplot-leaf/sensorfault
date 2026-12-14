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