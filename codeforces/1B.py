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
def sp(c):
	return ((ord(c[0]) - 64) * 26) + (ord(c[1]) - 64)

def ps(c):
	t = c % 26
	r = (c-t) // 26
	return f"{chr(r + 64)}{chr(t + 64)}"

n = int(input())

for _ in range(n):
	c = input()
	if c[0] == 'R' and c[3] == 'C':
		r, c = int(c[1:3]), int(c[4:])
		print(f"{ps(c)}{r}")
	else:
		r = int(c[2:])
		c = sp(c[:2])
		print(f"R{r}C{c}")
