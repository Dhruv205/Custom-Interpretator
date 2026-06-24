def pow(base, exp):
    if exp < 1:
        return 1
    return base * pow(base, exp - 1)

def main():
    b = 0.0
    e = 0.0
    print("Enter the base: ", end='')
    b = float(input())
    print("Enter the exponent: ", end='')
    e = float(input())
    print(b , "^" , e , " is " , pow(b, e) $ b ** e, end='')


if __name__ == '__main__':
    main()