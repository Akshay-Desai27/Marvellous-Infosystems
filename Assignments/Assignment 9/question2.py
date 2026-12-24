def chkGreater(a,b):
    if a>b:
        return a
    else:
        return b
        


def main():
    num1 = int(input("Enter 1st Number :"))
    num2 = int(input("Enter 2nd number :"))

    greater = chkGreater(num1,num2)
    print("The greter number is",greater)

if __name__ == "__main__":
    main()