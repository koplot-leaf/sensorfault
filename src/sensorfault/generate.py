"""정상적인 센서 신호를 만드는 함수들"""
import math
import random


def temperature(n, base=25.0, noise=0.5, seed=None):
    """온도 값 n개를 만든다. base는 평균 온도, noise는 흔들리는 정도."""
    rng = random.Random(seed)  # seed가 같으면 항상 같은 데이터가 나온다
    return [round(base + rng.gauss(0, noise), 2) for _ in range(n)]


def vibration(n, amplitude=1.0, freq=0.1, noise=0.1, seed=None):
    """모터 진동처럼 출렁이는 신호(사인파 + 노이즈)를 만든다."""
    rng = random.Random(seed)
    return [
        round(amplitude * math.sin(2 * math.pi * freq * i) + rng.gauss(0, noise), 3)
        for i in range(n)
    ]