import sensorfault as sf

data = sf.vibration(10, seed=1)
broken = sf.drift(data, rate=0.1)
broken = sf.inject_spike(broken, 5, 9.9)

print("정상:", data)
print("고장:", broken)