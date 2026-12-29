square = lambda no : no * no

def main():
    data = [1, 2, 3, 4, 5]

    print("Input data", data)

    mdata = list(map(square, data))
    print("Data after map", mdata)


if __name__ == '__main__':
    main()