import sys


def main() -> None:
    input = sys.stdin.readline
    h, w = map(int, input().split())
    board = [list(input().strip()) for _ in range(h)]

    dirs = [(-1, 0), (0, 1), (1, 0), (0, -1)]  # N, E, S, W
    dir_char = ["^", ">", "v", "<"]

    def in_bounds(r: int, c: int) -> bool:
        return 0 <= r < h and 0 <= c < w

    def adj_dirs(r: int, c: int):
        out = []
        for d, (dr, dc) in enumerate(dirs):
            nr, nc = r + dr, c + dc
            if in_bounds(nr, nc) and board[nr][nc] == "#":
                out.append(d)
        return out

    cells = []
    for r in range(h):
        for c in range(w):
            if board[r][c] == "#":
                cells.append((r, c))

    total = len(cells)

    endpoints = []
    for r, c in cells:
        if len(adj_dirs(r, c)) == 1:
            endpoints.append((r, c))

    if not endpoints:
        endpoints = [cells[0]]

    def build_path(start):
        path = []
        prev = None
        cur = start
        seen = set()

        while True:
            if cur in seen:
                return None
            seen.add(cur)
            path.append(cur)

            next_nodes = []
            cr, cc = cur
            for d in adj_dirs(cr, cc):
                dr, dc = dirs[d]
                nr, nc = cr + dr, cc + dc
                nxt = (nr, nc)
                if nxt != prev:
                    next_nodes.append(nxt)

            if not next_nodes:
                break
            if len(next_nodes) != 1:
                return None

            prev, cur = cur, next_nodes[0]

        if len(path) != total:
            return None
        return path

    def path_to_answer(path):
        if path is None or len(path) < 3:
            return None

        edge_dirs = []
        for i in range(len(path) - 1):
            r1, c1 = path[i]
            r2, c2 = path[i + 1]
            dr, dc = r2 - r1, c2 - c1
            try:
                d = dirs.index((dr, dc))
            except ValueError:
                return None
            edge_dirs.append(d)

        if len(edge_dirs) % 2 != 0:
            return None

        seg_dirs = []
        for i in range(0, len(edge_dirs), 2):
            if edge_dirs[i] != edge_dirs[i + 1]:
                return None
            seg_dirs.append(edge_dirs[i])

        if not seg_dirs:
            return None

        cmd = []
        cur_dir = seg_dirs[0]
        for d in seg_dirs:
            diff = (d - cur_dir) % 4
            if diff == 1:
                cmd.append("R")
            elif diff == 3:
                cmd.append("L")
            elif diff == 2:
                cmd.append("R")
                cmd.append("R")
            cmd.append("A")
            cur_dir = d

        sr, sc = path[0]
        return (sr, sc, seg_dirs[0], "".join(cmd))

    best = None

    for s in endpoints:
        ans = path_to_answer(build_path(s))
        if ans is None:
            continue
        if best is None or len(ans[3]) < len(best[3]):
            best = ans

    if best is None:
        # Fallback: reverse direction from an endpoint candidate
        # (valid inputs should normally never hit this branch).
        s = endpoints[0]
        ans = path_to_answer(build_path(s))
        if ans is None:
            return
        best = ans

    sr, sc, d, cmd = best
    print(sr + 1, sc + 1)
    print(dir_char[d])
    print(cmd)


if __name__ == "__main__":
    main()
