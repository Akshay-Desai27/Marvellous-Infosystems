from Arithmetic import *

def main():
    value1 = int(input("Enter 1st number :"))
    value2 = int(input("Enter 2nd number :"))

    ans = addition(value1,value2)
    
    print("Addition is :", ans)

    ans = substraction(value1,value2)
    
    print("Substraction is :", ans)

if __name__ == "__main__":
    main()


#to add all the function at a time