import sensorfault as sf


def test_length():
    assert len(sf.temperature(10)) == 10


def test_same_seed_same_data():
    assert sf.vibration(5, seed=1) == sf.vibration(5, seed=1)


def test_drift():
    assert sf.drift([0, 0, 0], rate=1) == [0, 1, 2]


def test_stuck():
    assert sf.stuck([1, 2, 3, 4], start=1) == [1, 2, 2, 2]


def test_spike():
    assert sf.inject_spike([1, 1, 1], 1, 99) == [1, 99, 1]


def test_dropout_all():
    assert sf.dropout([1, 2, 3], prob=1) == [None, None, None]

def test_saturate():
    assert sf.saturate([1, 5, 9], max_value=6) == [1, 5, 6]


def test_quantize():
    assert sf.quantize([1.2, 1.4], step=0.5) == [1.0, 1.5]


def test_moving_average():
    assert sf.moving_average([2, 4, 6], size=2) == [2.0, 3.0, 5.0]


def test_remove_outliers():
    data = [1] * 20 + [100]
    assert sf.remove_outliers(data, limit=3)[-1] is None

def test_detect_stuck():
    data = sf.stuck(sf.temperature(50, seed=1), start=20)
    assert any("stuck" in r for r in sf.detect_fault(data))


def test_detect_dropout():
    data = sf.dropout(sf.temperature(100, seed=1), prob=0.2, seed=1)
    assert any("dropout" in r for r in sf.detect_fault(data))


def test_detect_spike():
    data = sf.inject_spike(sf.temperature(100, seed=1), 50, 99)
    assert any("spike" in r for r in sf.detect_fault(data))


def test_detect_drift():
    data = sf.drift(sf.temperature(100, seed=1), rate=0.1)
    assert any("drift" in r for r in sf.detect_fault(data))