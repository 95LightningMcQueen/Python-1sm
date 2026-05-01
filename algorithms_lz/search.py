from sort import selection_sort 


def linear_search(arr, target):
	n = len(arr)
	count = 0
	for i in range(n):
		count += 1
		if arr[i] == target:
			return i, count
	return 'No target element'
	
def binary_search(arr, target):
	n = len(arr)
	selection_sort(arr)
	count = 0
	left = 0
	right = n - 1
	while left <= right:
		count += 1
		mid = (left + right) // 2
		if arr[mid] == target:
			return mid, count
		elif arr[mid] > target:
			left = mid + 1
		else:
			right = mid - 1
	return 'No target element'
