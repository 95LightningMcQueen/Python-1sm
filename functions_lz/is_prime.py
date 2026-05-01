def is_prime (n):
	if n < 2:
		return 'Not prime number'
	for i in range(2, n):
		if n % i == 0:
			return 'Not prime number' 
	return 'Prime number'
