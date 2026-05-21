import sys

def solve() -> None:
    data = list(map(int, sys.stdin.buffer.read().split()))
    if not data:
        return

    t = data[0]
    idx = 1
    answers = []

    for _ in range(t):
        n = data[idx]
        idx += 1
        services = data[idx:idx + n]
        idx += n

        count_300 = 0
        count_over_600 = 0
        mid = []

        for m in services:
            if m == 300:
                count_300 += 1
            elif m <= 600:
                mid.append(m)
            else:
                count_over_600 += 1

        mid.sort()
        m_len = len(mid)

        # 301~600끼리 만들 수 있는 최대 쌍 개수
        left = 0
        right = m_len - 1
        max_mid_pairs = 0
        while left < right:
            if mid[left] + mid[right] <= 900:
                max_mid_pairs += 1
                left += 1
                right -= 1
            else:
                right -= 1

        best = 10**18
        for pair_cnt in range(max_mid_pairs + 1):
            unmatched_mid = m_len - 2 * pair_cnt

            if count_300 < unmatched_mid:
                # 300이 부족하면 남는 mid는 단독 배치
                bins_without_over_600 = m_len - pair_cnt
            else:
                # 남는 300은 (300,300,300)으로 최대한 묶는다
                leftover_300 = count_300 - unmatched_mid
                bins_without_over_600 = (
                    m_len
                    - pair_cnt
                    + leftover_300 // 3
                    + (1 if leftover_300 % 3 else 0)
                )

            if bins_without_over_600 < best:
                best = bins_without_over_600

        answers.append(str(count_over_600 + best))

    sys.stdout.write("\n".join(answers))


if __name__ == "__main__":
    solve()
