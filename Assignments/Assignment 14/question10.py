maxi = lambda n1,n2,n3 : max(n1,n2,n3)

def main():
    num1 = int(input("enter 1st number : "))
    num2 = int(input("enter 2nd number : "))
    num3 = int(input("enter 3rd number : "))
    
    result = maxi(num1,num2,num3)
    print("Gretest", result)

if __name__ == "__main__":
    main()