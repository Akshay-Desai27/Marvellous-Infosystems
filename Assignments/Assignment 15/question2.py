checkeven = lambda no : no % 2 == 0

def main():
    data = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]

    print("Input data", data)

    fdata = list(filter(checkeven, data))
    print("Data after filter", fdata)


if __name__ == '__main__':
    main()