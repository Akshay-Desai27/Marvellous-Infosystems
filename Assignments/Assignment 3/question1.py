def multiplication(num1,num2):
    answer = num1*num2
    return answer

def main():
    a = int(input("Enter 1st Number : "))
    b = int(input("Enter 2nd Number : "))
    
    result=multiplication(a,b)
    print("The multiplication is",result)

if __name__ == "__main__":
    main()
    