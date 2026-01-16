from basenet.algorithms.barabasi_albert import generate


def test_ba_edge_count():
    n, m = 20, 2
    net = generate(n=n, m=m, seed=1)
    # initial fully connected seed_size=m+1 has (m+1 choose 2)
    seed_edges = (m + 1) * m // 2
    added_edges = (n - (m + 1)) * m
    assert len(net.edges) == seed_edges + added_edges
