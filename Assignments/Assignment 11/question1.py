# Write a program to accept the number and check the number is prime or not 


def main():
    num = int(input("Enter the number : "))
    bool = 0
     
    for i in range(2,num):
        if num%i == 0:
            bool = 1
        
        
    if bool == 0:
        print("Prime")
    else:
        print("Not Prime")

if __name__ == "__main__":
    main()