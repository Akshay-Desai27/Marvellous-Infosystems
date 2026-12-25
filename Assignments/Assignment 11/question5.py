#number is palindrome or not 

def main():
    num1 = int(input("Enter the number : "))
    num2 = num1
    
    rev = 0
    
    while(num2 > 0 ):
        m = num2 % 10
        rev = (rev*10) + m
        num2 = num2//10
    
    if rev==num1:
        print("Palindrome")
    else:
        print("Not Palindrome")
    

if __name__ == "__main__":
    main()