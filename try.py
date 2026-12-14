import sensorfault as sf

data = sf.vibration(10, seed=1)
broken = sf.inject_spike(data, 5, 9.9)   # 스파이크 고장
fixed = sf.moving_average(broken, 3)     # 이동평균으로 완화

print("정상:", data)
print("고장:", broken)
print("정리:", fixed)