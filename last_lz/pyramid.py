import math


pyramid_volume = lambda s1, s2, h: (h * (s1 + math.sqrt(s1 * s2) + s2))/3

def get_result(s1, s2, h):
	return pyramid_volume(s1, s2, h)