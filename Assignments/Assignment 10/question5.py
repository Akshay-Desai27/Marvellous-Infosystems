# all odd numbers till the n number

def main():
    num = int(input("Enter the Number : "))
    
    for i in range(1,num+1):
        if i%2==0:
            pass
        else:
            print(i)

if __name__ == "__main__":
    main()