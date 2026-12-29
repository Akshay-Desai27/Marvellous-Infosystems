addition = lambda n1 , n2 : n1+n2

def main():
    num1 = int(input("Enter the number : "))
    num2 = int(input("Enter the number : "))
    
    result = addition(num1 , num2)
    print("Addition = ",result)

if __name__ == "__main__":
    main()