from basenet.algorithms.erdos_renyi import generate
from basenet.io.json_io import dumps

if __name__ == "__main__":
    net = generate(n=25, p=0.12, directed=False, weighted=True, seed=7)
    print(dumps(net))
