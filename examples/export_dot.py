from basenet.algorithms.watts_strogatz import generate
from basenet.io.dot_io import to_dot

if __name__ == "__main__":
    net = generate(n=30, k=6, beta=0.25, seed=2)
    print(to_dot(net))
