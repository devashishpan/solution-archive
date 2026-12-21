"""
B. Spreadsheets
time limit per test - 10 seconds
memory limit per test - 64 megabytes
In the popular spreadsheets systems (for example, in Excel) the following numeration of columns is used.
The first column has number A, the second — number B, etc. till column 26 that is marked by Z.
Then there are two-letter numbers: column 27 has number AA, 28 — AB, column 52 is marked by AZ.
After ZZ there follow three-letter numbers, etc.

The rows are marked by integer numbers starting with 1. The cell name is the concatenation of the column and
the row numbers. For example, BC23 is the name for the cell that is in column 55, row 23.

Sometimes another numeration system is used: RXCY, where X and Y are integer numbers, showing the column and
the row numbers respectfully. For instance, R23C55 is the cell from the previous example.

Your task is to write a program that reads the given sequence of cell coordinates and produce each item
written according to the rules of another numeration system.

Input ->
The first line of the input contains integer number n (1 ≤ n ≤ 105), the number of coordinates in the test.
Then there follow n lines, each of them contains coordinates. All the coordinates are correct,
there are no cells with the column and/or the row numbers larger than 106 .

Output ->
Write n lines, each line should contain a cell coordinates in the other numeration system.

Examples :

Input ->
2
R23C55
BC23

Output ->
BC23
R23C55
"""
import sys

_ord_A = ord("A") - 1
_alpha = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
_col_to_num: dict[str,int] = {}
_num_to_col: dict[int,str] = {}

def solve():
	t = sys.stdin.read().split()
	if not t:
		return

	out = []
	append = out.append
	for s in t[1:]:
		if s[0] == 'R' and s[1].isdigit():
			c_pos = s.find('C',2)
			if c_pos != -1:
				row = s[1:c_pos]
				col = int(s[c_pos +1 :])
				col_str = _num_to_col.get(col)
				if col_str is None:
					n = col
					chars = []
					while n:
						n, rem = divmod(n-1, 26)
						chars.append(_alpha[rem])
					col_str = "".join(reversed(chars))
					_num_to_col[col] = col_str
				append(f"{col_str}{row}")
				continue
		i = 1
		while s[i] >= "A":
			i+=1
		col_str = s[:i]
		col = _col_to_num.get(col_str)
		if col is None:
			col = 0
			for ch in col_str:
				col = col * 26 + (ord(ch) - _ord_A)
			_col_to_num[col_str] = col
		append(f"R{s[i:]}C{col}")
	sys.stdout.write("\n".join(out) + "\n")

if "__main__" == __name__:
	solve()
