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