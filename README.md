# sensorfault
센서 고장 시뮬레이터 + 진단 학습 도구

# sensorfault

센서의 **정상 상태와 고장 상태를 장비 없이 재현**하고, 고장 탐지 코드를 연습할 수 있는 학습용 파이썬 라이브러리입니다.

## 설치

```
pip install git+https://github.com/koplot-leaf/sensorfault
```

## 빠른 시작

```python
import sensorfault as sf

data = sf.vibration(100, seed=1)      # 정상 모터 진동
broken = sf.drift(data, rate=0.02)    # 서서히 틀어지는 고장
broken = sf.dropout(broken, prob=0.05, seed=1)  # 통신 끊김 5%
clean = sf.moving_average(broken, 5)  # 정리
```

## 기능

| 구분 | 함수 | 설명 |
|---|---|---|
| 생성 | `temperature`, `vibration` | 정상 신호 만들기 |
| 고장 | `drift`, `stuck`, `dropout`, `inject_spike`, `saturate`, `quantize` | 고장 재현 |
| 정리 | `moving_average`, `remove_outliers` | 노이즈·이상치 처리 |

모든 생성 함수는 `seed`를 지원해서 같은 데이터를 다시 만들 수 있습니다.

## 주의

이 라이브러리가 만드는 것은 **시뮬레이션 데이터**입니다. 보고서에 사용할 때는 실측 데이터가 아님을 밝혀 주세요.

## 라이선스

MIT
