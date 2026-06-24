def is_palindrome(n):
    rev = 0.0
    cpy = 0.0
    cpy = n
    while n:
        rev = (rev * 10) + (n % 10)
        n //= 10
    return rev == cpy

def main():
    n = 0.0
    print("Enter a positive number: ", end='')
    n = float(input())
    if n < 0:
        print("The number must be positive")
elif is_palindrome(n):
    print(n , " is a palindrome")
else:
print(n , " is not a palindrome")


if __name__ == '__main__':
    main()