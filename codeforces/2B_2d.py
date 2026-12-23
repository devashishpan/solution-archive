"""
B. The least round way
time limit per test - 2 seconds
memory limit per test - 64 megabytes
There is a square matrix n × n, consisting of non-negative integer numbers. You should find such a way on it that
 - starts in the upper left cell of the matrix;
 - each following cell is to the right or down from the current cell;
 - the way ends in the bottom right cell.
Moreover, if we multiply together all the numbers along the way, the result should be the least "round".
In other words, it should end in the least possible number of zeros.

Input
The first line contains an integer number n (2 ≤ n ≤ 1000), n is the size of the matrix.
Then follow n lines containing the matrix elements (non-negative integer numbers not exceeding 109).

Output
In the first line print the least number of trailing zeros. In the second line print the correspondent way itself.

Examples ->
Input ->
3
1 2 3
4 5 6
7 8 9

Output ->
0
DDRR

"""
import sys


def count_factors(x, p):
    if x == 0:
        return 1  # Placeholder; zeros are handled explicitly
    cnt = 0
    while x % p == 0:
        cnt += 1
        x //= p
    return cnt

def solve():
	readline = sys.stdin.readline
	first_line = readline()
	if not first_line:
		return

	n = int(first_line)
	grid = []
	idx = 1
	zero_pos = None

	for r in range(n):
		row = []
		tokens = readline().split()
		for c in range(n):
			val = int(tokens[c])
			idx += 1
			if val == 0:
				zero_pos = (r, c)
			row.append(val)
		grid.append(row)

    #print(grid)

	def run_dp(p):
		dp = [[0] * n for _ in range(n)]
		parent = [[''] * n for _ in range(n)]

		dp[0][0] = count_factors(grid[0][0], p)

		for c in range(1, n):
			dp[0][c] = dp[0][c - 1] + count_factors(grid[0][c], p)
			parent[0][c] = 'R'

		for r in range(1, n):
			dp[r][0] = dp[r - 1][0] + count_factors(grid[r][0], p)
			parent[r][0] = 'D'

		for r in range(1, n):
			for c in range(1, n):
				cost = count_factors(grid[r][c], p)
				if dp[r - 1][c] < dp[r][c - 1]:
					dp[r][c] = dp[r - 1][c] + cost
					parent[r][c] = 'D'
				else:
					dp[r][c] = dp[r][c - 1] + cost
					parent[r][c] = 'R'

		path = []
		r, c = n - 1, n - 1
		while r > 0 or c > 0:
			move = parent[r][c]
			path.append(move)
			if move == 'D':
				r -= 1
			else:
				c -= 1
		path.reverse()

		return dp[n - 1][n - 1], ''.join(path)

	ans2, path2 = run_dp(2)
	ans5, path5 = run_dp(5)

	if ans2 < ans5:
		best_ans, best_path = ans2, path2

	else:
		best_ans, best_path = ans5, path5

	if zero_pos is not None and best_ans > 1:
		zr, zc = zero_pos
		best_ans = 1
		best_path = ('D' * zr) + ('R' * zc) + ('D' * (n - 1 - zr)) + ('R' * (n - 1 - zc))
	print(best_ans)
	print(best_path)

if __name__ == '__main__':
	solve()
