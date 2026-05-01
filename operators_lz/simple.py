def is_in_interval(n):
	if n < 2 or n > 25:
		return False
	return True

def is_simple (n):
	if not is_in_interval(n):
		return 'Out of interval'
	for i in range(2, n):
		if n % i == 0:
			return 'N' 
	return 'Y'
