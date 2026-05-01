from evclid import algorithm_evclida
from notation import convert_to_base
from perfection import is_perfect
from subsequence import get_longest


def main():
    print('Select task:')
    print('1. GCD (Evclidean Algorithm)')
    print('2. Base Conversion')
    print('3. Perfect Number Check')
    print('4. Longest Palindrome in text')
    choice = input('Enter choice (1-4): ')
    if choice == '1':
        a = int(input('Enter first number: '))
        b = int(input('Enter second number: '))
        print('GCD:', algorithm_evclida(a, b))
    elif choice == '2':
        n = int(input('Enter decimal number: '))
        base = int(input('Enter base (2-16): '))
        print('Result:', convert_to_base(n, base))
    elif choice == '3':
        n = int(input('Enter number: '))
        res = is_perfect(n)
        if res == True:
            print('The number is perfect')
        elif res == False:
            print('The number is not perfect')
        else:
            print(res)
    elif choice == '4':
        text = input('Enter text: ')
        print('Longest palindrome:', get_longest(text))
    else:
        print('Wrong choice')

if __name__ == '__main__':
    main()
