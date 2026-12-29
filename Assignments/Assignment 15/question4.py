from functools import reduce

add = lambda no1, no2 : no1 + no2

def main():
    data = [10, 20, 30, 40, 50]

    print("Input data", data)

    rdata = reduce(add, data)
    print("Addition of all elements", rdata)


if __name__ == '__main__':
    main()