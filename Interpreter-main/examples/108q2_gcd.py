def gcd(x, y):
    if y == 0:
        return x
else:
    return gcd(y, x%y)

def main():
num1 = 0.0
num1 = float(input())
num2 = 0.0
num2 = float(input())
print(gcd(num1, num2), end='')


if __name__ == '__main__':
    main()