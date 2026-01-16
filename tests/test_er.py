from basenet.algorithms.erdos_renyi import generate


def test_er_reproducible():
    a = generate(20, 0.2, seed=42, weighted=True).to_dict()
    b = generate(20, 0.2, seed=42, weighted=True).to_dict()
    assert a == b


def test_er_p_zero():
    net = generate(10, 0.0, seed=1)
    assert len(net.edges) == 0
