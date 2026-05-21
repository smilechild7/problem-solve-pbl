import sys
from collections import deque


def solve() -> None:
    input = sys.stdin.buffer.readline
    first = input().split()
    if not first:
        return

    n = int(first[0])
    k = int(first[1])

    children = [None] * (n + 1)
    indegree = [0] * (n + 1)

    for i in range(1, n + 1):
        row = list(map(int, input().split()))
        r = row[0]
        if r:
            nxt = row[1:]
            children[i] = nxt
            for v in nxt:
                indegree[v] += 1
        else:
            children[i] = ()

    q = deque(i for i in range(1, n + 1) if indegree[i] == 0)

    received = [0] * (n + 1)
    received[1] = k

    while q:
        u = q.popleft()
        c = received[u]
        nxt = children[u]
        r = len(nxt)
        if c == 0 or r == 0:
            for v in nxt:
                indegree[v] -= 1
                if indegree[v] == 0:
                    q.append(v)
            continue

        base = c // r
        extra = c - base * r

        if base:
            for v in nxt:
                received[v] += base
        for j in range(extra):
            received[nxt[j]] += 1

        for v in nxt:
            indegree[v] -= 1
            if indegree[v] == 0:
                q.append(v)

    sys.stdout.write(" ".join(map(str, received[1:])))


if __name__ == "__main__":
    solve()
