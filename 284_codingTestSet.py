import sys
input = sys.stdin.readline

def solve():
    N, T = map(int, input().split())
    for _ in range(T):
        arr = list(map(int, input().split()))
        c = []
        d = []
        for i in range(N - 1):
            c.append(arr[2 * i])
            d.append(arr[2 * i + 1])
        c.append(arr[2 * N - 2])

        def check(k):
            for i in range(N):
                if i == 0:
                    need = max(0, k - c[0])
                    if need > d[0]:
                        return False
                    y = need
                elif i < N - 1:
                    avail = c[i] + (d[i - 1] - y)
                    need = max(0, k - avail)
                    if need > d[i]:
                        return False
                    y = need
                else:
                    avail = c[i] + (d[i - 1] - y)
                    if avail < k:
                        return False
            return True

        lo, hi = 0, 2 * 10**12
        while lo < hi:
            mid = (lo + hi + 1) // 2
            if check(mid):
                lo = mid
            else:
                hi = mid - 1
        print(lo)

solve()
