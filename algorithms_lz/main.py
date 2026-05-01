import random
from sort import bubble_sort, selection_sort
from search import linear_search, binary_search


def main():
    print('Select Task:')
    print('1. Sorting (bubble and selection)')
    print('2. Searching (linear and binary)')
    choice = input('Enter 1 or 2: ')
    if choice == '1':
        nums = [random.randint(0, 1000000) for _ in range(100)]
        print('Original array:', nums)
        sorted_bub, count_bub = bubble_sort(list(nums))
        sorted_sel, count_sel = selection_sort(list(nums))
        print('Results:\nSorted array:', sorted_bub)
        print('Bubble sort count:', count_bub)
        print('Selection sort count:', count_sel)
    elif choice == '2':
        arr = random.sample(range(0, 1000000), 100)
        print('Array:', arr)
        try:
            target = int(input('Enter number to find: '))
            res_lin, count_lin = linear_search(arr, target)
            res_bin, count_bin = binary_search(arr, target)
            if res_lin != 'No target element':
                print(f'Results:\nLinear Search: Index {res_lin}, Count: {count_lin}')
                print(f'Binary Search: Index {res_bin}, Count: {count_bin}')
            else:
                print('Result:', res_lin)
        except:
            print('Input error: please enter an integer')
    else:
        print('Wrong choice')

if __name__ == "__main__":
    main()
