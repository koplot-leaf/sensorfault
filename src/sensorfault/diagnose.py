"""데이터를 보고 어떤 고장인지 알아내는 함수 (규칙 기반)"""


def detect_fault(data, stuck_len=5, spike_limit=3.0, dropout_ratio=0.03):
    """의심되는 고장 목록을 돌려준다. 문제가 없으면 빈 리스트."""
    found = []
    values = [v for v in data if v is not None]

    # 1) 결측: None 비율이 기준보다 높으면
    missing = len(data) - len(values)
    if data and missing / len(data) >= dropout_ratio:
        found.append(f"dropout 의심: 결측 {missing}개")

    if len(values) < 2:
        return found

    # 2) 멈춤: 같은 값이 stuck_len번 이상 연속이면
    run = 1
    for i in range(1, len(values)):
        run = run + 1 if values[i] == values[i - 1] else 1
        if run == stuck_len:
            found.append(f"stuck 의심: {i - stuck_len + 2}~{i + 1}번째 값부터 고정")
            break

    # 3) 스파이크: 평균에서 너무 멀리 떨어진 값
    mean = sum(values) / len(values)
    std = (sum((v - mean) ** 2 for v in values) / len(values)) ** 0.5
    if std > 0:
        spikes = [i for i, v in enumerate(data)
                  if v is not None and abs(v - mean) > spike_limit * std]
        if spikes:
            found.append(f"spike 의심: {spikes[0]}번째 값 등 {len(spikes)}개")

    # 4) 드리프트: 앞쪽 평균과 뒤쪽 평균이 많이 다르면
    half = len(values) // 2
    first = sum(values[:half]) / half
    second = sum(values[half:]) / (len(values) - half)
    if std > 0 and abs(second - first) > std:
        found.append("drift 의심: 뒤쪽 평균이 앞쪽과 크게 다름")

    return found