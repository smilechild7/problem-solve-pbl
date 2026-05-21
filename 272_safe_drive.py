import sys


def build_transitions():
    # in_dir/out_dir: 0=left, 1=down, 2=right, 3=up
    transitions = [[() for _ in range(4)] for _ in range(13)]

    for i in range(4):
        # Signals 1~4: straight + left + right (no U-turn), one incoming dir each
        transitions[i + 1][i] = ((i + 1) % 4, (i + 2) % 4, (i + 3) % 4)
        # Signals 5~8: straight + left
        transitions[i + 5][i] = ((i + 2) % 4, (i + 3) % 4)
        # Signals 9~12: straight + right
        transitions[i + 9][i] = ((i + 1) % 4, (i + 2) % 4)

    return transitions


def solve():
    input_data = list(map(int, sys.stdin.buffer.read().split()))
    if not input_data:
        return

    n, t = input_data[0], input_data[1]
    idx = 2

    signals = [[None] * n for _ in range(n)]
    for r in range(n):
        for c in range(n):
            signals[r][c] = input_data[idx:idx + 4]
            idx += 4

    transitions = build_transitions()

    dr = (0, 1, 0, -1)   # left, down, right, up
    dc = (-1, 0, 1, 0)
    opposite = (2, 3, 0, 1)

    # Start: enters (0,0) from below => in_dir = down(1)
    current = {(0, 0, 1)}
    visited = [[False] * n for _ in range(n)]
    visited[0][0] = True

    for minute in range(t):
        if not current:
            break

        nxt = set()
        phase = minute % 4

        for r, c, in_dir in current:
            signal_id = signals[r][c][phase]
            for out_dir in transitions[signal_id][in_dir]:
                nr = r + dr[out_dir]
                nc = c + dc[out_dir]
                if 0 <= nr < n and 0 <= nc < n:
                    nxt.add((nr, nc, opposite[out_dir]))
                    visited[nr][nc] = True

        current = nxt

    answer = sum(sum(row) for row in visited)
    print(answer)


if __name__ == "__main__":
    solve()
