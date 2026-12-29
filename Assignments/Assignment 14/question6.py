checkodd = lambda n : n%2!=0

def main():
    num = int(input("Enter the number : "))
    
    result = checkodd(num)
    print(result)

if __name__ == "__main__":
    main()