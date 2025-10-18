import sys

def solve(n=None, W=None, P=None, T=None):
    if n is None:
        input = sys.stdin.readline
        n, W = map(int, input().split())
        P = list(map(int, input().split()))
        T = list(map(int, input().split()))

    echoed = [False] * n

    def is_ancestor(a, b):
        while b >= 0:
            if b == a:
                return True
            b = P[b] - 1
        return False

    for i in range(n):
        for j in range(n):
            if i == j:
                continue
            if 0 < T[j] - T[i] <= W and is_ancestor(i, j):
                echoed[i] = True
                break

    print(sum(echoed))
    return sum(echoed)

if __name__ == "__main__":
    solve()
