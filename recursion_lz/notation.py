def convert_to_base(n, base):
	chars = '0123456789ABCDEF'
	if n >= base:
		return convert_to_base(n // base, base) + chars[n % base]
	return chars[n]
