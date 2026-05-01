from pyramid import get_result
from archimed import check_plavuch

def main():
    print('Select task:')
    print('1. Pyramid volume')
    print('2. Archimedes law')
    choice = input('Enter number (1-2): ')
    if choice == '1':
        try:
            s1 = float(input('Enter top area (s1): '))
            s2 = float(input('Enter bottom area (s2): '))
            h = float(input('Enter height (h): '))
            res = get_result(s1, s2, h)
            print('Volume:', res)
        except:
            print('Input error')
    elif choice == '2':
        try:
            m = float(input('Enter mass: '))
            v = float(input('Enter volume: '))
            res = check_plavuch(m, v)
            print('Result:', res)
        except:
            print('Input error')
    else:
        print('Wrong choice') 	

if __name__ == '__main__':
    main()
