import math


def is_in_range(b, q, n):
	if -10000 <= b <= 10000 and 1 <= q <= 50 and 2 <= n <= 100:
		return True
	return False

def geoprogress(b, q, n):
	if not is_in_range(b, q, n):
		return 'Out of interval'
	if q == 1:
		s = b * n
	else:
		s = (b * (q ** n - 1))/(q - 1)
	return s
