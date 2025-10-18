import random

def generate_random_case(n=100, W=1000):
    P = [0]
    for i in range(1, n):
        if random.random() < 0.3:
            P.append(0)
        else:
            P.append(random.randint(1, i))
    T = [1]
    for i in range(1, n):
        T.append(T[-1] + random.randint(1, 10))

    return n, W, P, T


if __name__ == "__main__":
    n, W, P, T = generate_random_case()
    print(n, W)
    print(" ".join(map(str, P)))
    print(" ".join(map(str, T)))
