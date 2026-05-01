from geoprogress import geoprogress
from simple import is_simple
from operations import count_operations


def main():
    print('Select task:')
    print('1. Geometric progression')
    print('2. Simple number check')
    print('3. Count of operations')
    choice = input('Enter number (1-3): ')
    if choice == '1':
        try:
            b = int(input('Enter b: '))
            q = int(input('Enter q: '))
            n = int(input('Enter n: '))
            res = geoprogress(b, q, n)
            print('Result:', res)
        except:
            print('Input error')
    elif choice == '2':
        try:
            n = int(input('Enter n: '))
            res = is_simple(n)
            print('Result:', res)
        except:
            print('Input error')
    elif choice == '3':
        try:
            n = int(input('Enter n: '))
            res = count_operations(n)
            print('Result:', res)
        except:
            print('Input error')
    else:
        print('Wrong choice')

if __name__ == "__main__":
    main()
