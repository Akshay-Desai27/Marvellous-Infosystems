div5 = lambda n : n%5 == 0

def main():
    num = int(input("Enter a number : "))
    
    result = div5(num)
    print(result)

if __name__ == "__main__":
    main()