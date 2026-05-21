import sys
from bisect import bisect_left

def main():
    data = sys.stdin.buffer.read().split()
    idx = 0
    N = int(data[idx]); idx += 1

    events = []
    for _ in range(N):
        A = int(data[idx]); idx += 1
        proposals = []
        for j in range(A):
            s = int(data[idx]); idx += 1
            p = int(data[idx]); idx += 1
            proposals.append((s, p))
        proposals.sort()
        cur_max = 0
        for s, p in proposals:
            if p > cur_max:
                events.append((s, p - cur_max))
                cur_max = p

    events.sort()

    cum_s = []
    cum_rev = []
    total = 0
    for s, delta in events:
        total += delta
        if cum_s and cum_s[-1] == s:
            cum_rev[-1] = total
        else:
            cum_s.append(s)
            cum_rev.append(total)

    max_revenue = total

    M = int(data[idx]); idx += 1

    out = []
    for _ in range(M):
        q = int(data[idx]); idx += 1
        if q > max_revenue:
            out.append('-1')
        else:
            i = bisect_left(cum_rev, q)
            out.append(str(cum_s[i]))

    sys.stdout.write(' '.join(out) + '\n')

main()