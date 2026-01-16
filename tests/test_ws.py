from basenet.algorithms.watts_strogatz import generate


def test_ws_edges_reasonable():
    net = generate(n=20, k=6, beta=0.0, seed=1)
    # ring lattice edges should be n*k/2
    assert len(net.edges) == 20 * 6 // 2
