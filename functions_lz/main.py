from is_prime import is_prime
from sum import sum_list
from palindrom import is_palindrom
from sum_digits import sum_digits


def main():
    print('Select task:')
    print('1. Check prime number')
    print('2. Sum of list')
    print('3. Check palindrom')
    print('4. Sum of digits')
    choice = input('Enter number (1-4): ')
    if choice == '1':
        num = int(input('Enter number: '))
        print(is_prime(num))
    elif choice == '2':
        numbers = [10, 20, 30, 40]
        print('List:', numbers)
        print('Sum:', sum_list(numbers))
    elif choice == '3':
        word = input('Enter text: ')
        print(is_palindrom(word))
    elif choice == '4':
        num = int(input('Enter number: '))
        print('Result:', sum_digits(num))
    else:
        print('Wrong choice')

if __name__ == "__main__":
    main()
