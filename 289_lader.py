import sys
input = sys.stdin.readline

def solve():
    N, K = map(int, input().split())
    points = []
    for _ in range(N):
        x, y, k = map(int, input().split())
        points.append((x, y, k))

    ys = sorted(set(p[1] for p in points))
    ans = float('inf')

    for i in range(len(ys)):
        for j in range(i, len(ys)):
            y_lo, y_hi = ys[i], ys[j]
            # Filter points within y range
            filtered = [(p[0], p[2]) for p in points if y_lo <= p[1] <= y_hi]
            # Check all K colors present
            colors = set(p[1] for p in filtered)
            if len(colors) < K:
                continue
            # Sort by x, sliding window for min x-span covering all K colors
            filtered.sort()
            count = {}
            have = 0
            left = 0
            for right in range(len(filtered)):
                c = filtered[right][1]
                if c not in count or count[c] == 0:
                    count[c] = 0
                    have += 1
                count[c] += 1
                while have == K:
                    width = filtered[right][0] - filtered[left][0]
                    height = y_hi - y_lo
                    ans = min(ans, width * height)
                    lc = filtered[left][1]
                    count[lc] -= 1
                    if count[lc] == 0:
                        have -= 1
                    left += 1

    print(ans)

solve()
