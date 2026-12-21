import Arithmetic  
def main():
    value1 = int(input("Enter 1st number :"))
    value2 = int(input("Enter 2nd number :"))

    ans = Arithmetic.addition(value1,value2)
    
    print("Addition is :", ans)

    ans = Arithmetic.substraction(value1,value2)
    
    print("Substraction is :", ans)

if __name__ == "__main__":
    main()


#importing the module