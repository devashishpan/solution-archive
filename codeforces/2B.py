import sys


def solve():
    readline = sys.stdin.readline
    first_line = readline()
    if not first_line:
        return

    n = int(first_line)
    size = n * n
    c2 = bytearray(size)
    c5 = bytearray(size)
    zero_pos = None

    idx = 0
    for r in range(n):
        tokens = readline().split()
        for c in range(n):
            val = int(tokens[c])
            if val == 0:
                zero_pos = (r, c)
                c2[idx] = 1
                c5[idx] = 1
            else:
                cnt = 0
                while (val & 1) == 0:
                    cnt += 1
                    val >>= 1
                c2[idx] = cnt

                cnt = 0
                while val % 5 == 0:
                    cnt += 1
                    val //= 5
                c5[idx] = cnt
            idx += 1

    parent = bytearray(size)

    def run_dp(costs):
        dp = [0] * n
        dp[0] = costs[0]
        for c in range(1, n):
            dp[c] = dp[c - 1] + costs[c]
            parent[c] = 0

        for r in range(1, n):
            row_offset = r * n
            dp[0] += costs[row_offset]
            parent[row_offset] = 1
            for c in range(1, n):
                i = row_offset + c
                if dp[c] < dp[c - 1]:
                    dp[c] += costs[i]
                    parent[i] = 1
                else:
                    dp[c] = dp[c - 1] + costs[i]
                    parent[i] = 0

        path = []
        r, c = n - 1, n - 1
        while r > 0 or c > 0:
            if parent[r * n + c]:
                path.append('D')
                r -= 1
            else:
                path.append('R')
                c -= 1
        path.reverse()
        return dp[n - 1], ''.join(path)

    ans2, path2 = run_dp(c2)
    ans5, path5 = run_dp(c5)

    if ans2 < ans5:
        best_ans, best_path = ans2, path2
    else:
        best_ans, best_path = ans5, path5

    if zero_pos is not None and best_ans > 1:
        zr, zc = zero_pos
        best_ans = 1
        best_path = ('D' * zr) + ('R' * zc) + ('D' * (n - 1 - zr)) + ('R' * (n - 1 - zc))

    sys.stdout.write(f"{best_ans}\n{best_path}\n")

if __name__ == '__main__':
    solve()
