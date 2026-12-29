mcube = lambda n : n**3

def main():
    num = int(input("Enter the number : "))
    
    cube = mcube(num)
    print("The cube of the number is : ",cube)

if __name__ == "__main__":
    main()