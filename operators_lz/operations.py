def is_in_section(n):
	if 1 <= n <= 100000:
		return True
	return False

def count_operations(n):
	if not is_in_section(n):
		return 'Out of interval'
	if n % 3 == 0:
		return n // 3
	else:
		return (n // 3) + 1
