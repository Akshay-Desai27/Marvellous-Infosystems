# print reverse of the number

def main():
    num = int(input("Enter the number : "))

    rev = 0
    
    while(num > 0):
        m = num % 10 #gives last number
        rev = (rev * 10) + m 
        num = num//10 #remove the last digit 
        
    print("The reverse of the number is ",rev)

if __name__ == "__main__":
    main()