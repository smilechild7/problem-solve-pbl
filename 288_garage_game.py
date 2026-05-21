import sys


def solve() -> None:
    data = list(map(int, sys.stdin.buffer.read().split()))
    if not data:
        return

    n = data[0]
    ptr = 1

    cols = [[] for _ in range(n)]
    for _ in range(3 * n):
        for c in range(n):
            cols[c].append(data[ptr])
            ptr += 1

    initial_state = tuple(tuple(col) for col in cols)
    nn = n * n
    max_turn_score = 2 * nn

    row_of = [i // n for i in range(nn)]
    col_of = [i % n for i in range(nn)]
    neighbors = []
    for i in range(nn):
        r = row_of[i]
        c = col_of[i]
        adj = []
        if r > 0:
            adj.append(i - n)
        if r + 1 < n:
            adj.append(i + n)
        if c > 0:
            adj.append(i - 1)
        if c + 1 < n:
            adj.append(i + 1)
        neighbors.append(tuple(adj))

    def build_board_and_starts(state):
        starts = [len(col) - n for col in state]
        board = [0] * nn
        for c, col in enumerate(state):
            s = starts[c]
            idx = c
            for k in range(n):
                board[idx] = col[s + k]
                idx += n
        return board, starts

    def list_moves(state):
        board, starts = build_board_and_starts(state)
        visited = bytearray(nn)
        moves = []

        for start in range(nn):
            if visited[start]:
                continue

            color = board[start]
            stack = [start]
            visited[start] = 1

            size = 0
            min_r = max_r = row_of[start]
            min_c = max_c = col_of[start]
            rows_by_col = [[] for _ in range(n)]

            while stack:
                cur = stack.pop()
                r = row_of[cur]
                c = col_of[cur]

                size += 1
                rows_by_col[c].append(r)

                if r < min_r:
                    min_r = r
                if r > max_r:
                    max_r = r
                if c < min_c:
                    min_c = c
                if c > max_c:
                    max_c = c

                for nb in neighbors[cur]:
                    if not visited[nb] and board[nb] == color:
                        visited[nb] = 1
                        stack.append(nb)

            area = (max_r - min_r + 1) * (max_c - min_c + 1)
            score = size + area

            affected = []
            for c in range(n):
                if rows_by_col[c]:
                    rows_by_col[c].sort()
                    affected.append((c, tuple(rows_by_col[c])))
            moves.append((score, tuple(affected)))

        moves.sort(key=lambda x: x[0], reverse=True)
        return moves, starts

    def best_one_turn(state):
        board, _ = build_board_and_starts(state)
        visited = bytearray(nn)
        best = 2

        neigh = neighbors
        row = row_of
        col = col_of

        for start in range(nn):
            if visited[start]:
                continue

            color = board[start]

            has_same_neighbor = False
            for nb in neigh[start]:
                if board[nb] == color:
                    has_same_neighbor = True
                    break
            if not has_same_neighbor:
                visited[start] = 1
                continue

            stack = [start]
            visited[start] = 1
            size = 0
            min_r = max_r = row[start]
            min_c = max_c = col[start]

            while stack:
                cur = stack.pop()
                r = row[cur]
                c = col[cur]

                size += 1

                if r < min_r:
                    min_r = r
                elif r > max_r:
                    max_r = r
                if c < min_c:
                    min_c = c
                elif c > max_c:
                    max_c = c

                for nb in neigh[cur]:
                    if not visited[nb] and board[nb] == color:
                        visited[nb] = 1
                        stack.append(nb)

            area = (max_r - min_r + 1) * (max_c - min_c + 1)
            score = size + area
            if score > best:
                best = score

        return best

    def apply_move(state, starts, affected):
        new_state = list(state)
        for c, rows in affected:
            col = state[c]
            remove_idx = [starts[c] + r for r in rows]

            out = []
            j = 0
            m = len(remove_idx)
            for i, v in enumerate(col):
                if j < m and i == remove_idx[j]:
                    j += 1
                else:
                    out.append(v)
            new_state[c] = tuple(out)

        return tuple(new_state)

    best1_cache = {}

    answer = 0
    first_moves, starts0 = list_moves(initial_state)

    for score0, affected0 in first_moves:
        if score0 + 2 * max_turn_score <= answer:
            break

        state1 = apply_move(initial_state, starts0, affected0)
        second_moves, starts1 = list_moves(state1)

        best23 = 0
        for score1, affected1 in second_moves:
            if score1 + max_turn_score <= best23:
                break

            state2 = apply_move(state1, starts1, affected1)
            third = best1_cache.get(state2)
            if third is None:
                third = best_one_turn(state2)
                best1_cache[state2] = third
            total23 = score1 + third
            if total23 > best23:
                best23 = total23

        total = score0 + best23
        if total > answer:
            answer = total

    print(answer)


if __name__ == "__main__":
    solve()
