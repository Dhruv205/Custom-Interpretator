def f(n):
    if n == 0:
        return 1
    return n * f(n - 1)

def main():
    fact = 0.0
    fact = float(input())

    print(fact , "! = " , f(fact))


if __name__ == '__main__':
    main()