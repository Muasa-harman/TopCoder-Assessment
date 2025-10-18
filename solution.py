import sys
sys.setrecursionlimit(2 * 10**6)

def solve(n=None, W=None, P=None, T=None):
    if n is None:
        input = sys.stdin.readline
        n, W = map(int, input().split())
        P = list(map(int, input().split()))
        T = list(map(int, input().split()))

    children = [[] for _ in range(n)]
    roots = []
    for i in range(n):
        if P[i] == 0:
            roots.append(i)
        else:
            children[P[i] - 1].append(i)

    echoed = [False] * n

    def dfs(u):
        times = [T[u]]
        for v in children[u]:
            child_times = dfs(v)
            for t in child_times:
                if 0 < t - T[u] <= W:
                    echoed[u] = True
                    break
            times += child_times
        times.sort()
        while times and times[-1] - times[0] > W:
            times.pop(0)
        return times

    for r in roots:
        dfs(r)

    print(sum(echoed))
    return sum(echoed)
    

if __name__ == "__main__":
    solve()


