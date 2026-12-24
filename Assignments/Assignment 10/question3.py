# factorial of the number

def main():
    num = int(input("Enter the Number : "))
    
    fact = 1
    
    for i in range (1,num+1):
        fact = fact*i
    
    print("The Factorial of the Number is",fact)

if __name__ == "__main__":
    main()