def algorithm_evclida(a, b):
	if b != 0:
		return algorithm_evclida(b, a % b)
	return a
