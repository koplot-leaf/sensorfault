import sensorfault as sf

normal = sf.temperature(100, seed=1)
print("정상 데이터:", sf.detect_fault(normal))

broken = sf.stuck(normal, start=40)
print("멈춤 고장:", sf.detect_fault(broken))

broken = sf.inject_spike(normal, 50, 99)
print("스파이크 고장:", sf.detect_fault(broken))