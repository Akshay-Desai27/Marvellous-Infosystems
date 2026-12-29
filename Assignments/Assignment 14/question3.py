maxm = lambda n1, n2 : max(n1,n2)


def main():
    num1 = int(input("Enter the 1st Number : "))
    num2 = int(input("Enter the 2nd Numbner : "))
    
    result = maxm(num1, num2)
    
    print("The maximum is : ",result)
    
if __name__ == "__main__":
    main()