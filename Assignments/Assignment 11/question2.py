# To count the number of digits in the number

def main():
    num = int(input("Ente the number :"))
    
    sum = 1
    
    while(num > 10):
        num = num/10
        sum = sum+1
    
    print("The number of digits are ", sum)

if __name__ == "__main__":
    main()