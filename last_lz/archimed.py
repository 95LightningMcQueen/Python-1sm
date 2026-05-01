def check_plavuch(mass, volume):
	plotnost_water = 1
	plotnost_obj = mass / volume
	if plotnost_obj >= plotnost_water:
		return 'Object sink'
	return 'Object dont sink'
