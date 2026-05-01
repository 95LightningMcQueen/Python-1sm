def bubble_sort(arr):
	n = len(arr)
	count = 0
	for i in range(n):
		for j in range(0, n - i - 1):
			if arr[j + 1] > arr[j]:
				arr[j+1], arr[j] = arr[j], arr[j+1]
			count += 1
		print(f'Step {i + 1}: {arr}')
	return arr, count

def selection_sort(arr):
	n = len(arr)
	count = 0
	for i in range(n):
		max_el= i
		for j in range(i + 1, n):
			if arr[max_el] < arr[j]:
				max_el = j
			count += 1
		arr[max_el], arr[i] = arr[i], arr[max_el]
		print(f'Step {i + 1}: {arr}')
	return arr, count
