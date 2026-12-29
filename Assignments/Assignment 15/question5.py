from functools import reduce

maximum = lambda no1, no2: no1 if no1 > no2 else no2

def main():
    data = [10, 45, 23, 89, 12, 67]

    print("Input data", data)

    rdata = reduce(maximum, data)
    print("Maximum element", rdata)


if __name__ == '__main__':
    main()