# N개의 노드와 N-1개의 간선 사이에는 사이클이 있을 수 없다.
# 따라서 노드 n 에서 m으로 가는 경우의 수는 오직 1가지이며,
# 최소 거리를 찾는 것이 아니라 거리만 구하면 끝이다.
# Rerooting 기법으로 O(N)에 해결

import sys
from collections import defaultdict

sys.setrecursionlimit(500_001)
input = sys.stdin.readline

N = int(input())
adj = defaultdict(list)

for _ in range(N - 1):
    a, b, w = map(int, input().split())
    adj[a].append((b, w))
    adj[b].append((a, w))

sz = [0] * (N + 1)
dist_sum = [0] * (N + 1)

def dfs1(u, parent):
    sz[u] = 1
    for v, w in adj[u]:
        if v == parent:
            continue
        dfs1(v, u)
        sz[u] += sz[v]
        dist_sum[1] += w * sz[v]

def dfs2(u, parent):
    for v, w in adj[u]:
        if v == parent:
            continue
        dist_sum[v] = dist_sum[u] + w * (N - 2 * sz[v])
        dfs2(v, u)

dfs1(1, -1)
dfs2(1, -1)

for i in range(1, N + 1):
    print(dist_sum[i])
