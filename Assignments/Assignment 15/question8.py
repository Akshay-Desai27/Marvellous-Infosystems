checkdivisible = lambda no: no % 3 == 0 and no % 5 == 0

def main():
    data = [5, 10, 15, 20, 30, 45, 60, 75, 90, 100]

    print("Input data", data)

    fdata = list(filter(checkdivisible, data))
    print("Data after filter", fdata)


if __name__ == '__main__':
    main()