def sum_divisions(n, sec_del):
	if sec_del == 1:
		return 1
	if n % sec_del == 0:
		return sec_del + sum_divisions(n, sec_del - 1)
	return sum_divisions(n, sec_del - 1)

def is_perfect(n):
	if n < 6:
		return False
	return sum_divisions(n, n // 2) == n
