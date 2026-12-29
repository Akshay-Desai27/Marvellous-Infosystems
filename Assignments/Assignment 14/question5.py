checkeven =lambda n : n%2==0
def main():
    num = int(input("Enter a number : "))
    
    result = checkeven(num)
    print(result)

if __name__ == "__main__":
    main()