def avg(a, i):
    if i == 0:
        return a.at(0)
    return (avg(a, i - 1) * i + a.at(i)) / (i + 1)

def main():
    a = None
    n = 0.0
    t = 0.0
    n = float(input())
    for i of range(n) start
    t = float(input())
    a.push(t)
print(round(avg(a, n - 1), 1))


if __name__ == '__main__':
    main()