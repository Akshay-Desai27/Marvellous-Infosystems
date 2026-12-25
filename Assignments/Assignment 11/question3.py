#sum of digits in the number

def main():
    num = int(input("Enter the number : "))
    
    sum = 0

    while(num>0):
        sum = sum + (num % 10)
        num = num//10
        
    print("The sum of digits is : ",sum)

if __name__ == "__main__":
    main()