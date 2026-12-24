#sum of natural number

def main():
    num = int(input("Enter the numner : "))
    
    sum = 0
    
    for i in range(1,num+1):
        sum = sum+i

    print("Sum of 1st n natural Number is",sum)

if __name__ == "__main__":
    main()