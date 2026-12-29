minm = lambda n1 , n2: min(n1,n2)


def main():
    num1 = int(input("Enter 1st Number : "))
    num2 = int(input("Enter 2nd Number : "))
    
    result = minm(num1 , num2)
    
    print("Min is : ",result)

if __name__ == "__main__":
    main()