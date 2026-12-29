checklength = lambda name: len(name) > 5

def main():
    data = ["Akshay", "Ram", "Python", "Computer", "Raj", "Programming"]

    print("Input data", data)

    fdata = list(filter(checklength, data))
    print("Data after filter", fdata)


if __name__ == '__main__':
    main()