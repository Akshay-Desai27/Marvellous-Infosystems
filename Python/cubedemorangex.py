def sumcube(num):
    result = 0
    
    for i in range(1,num+1):
        result = result + (i**3)
    
    return result
    
    
def main():
    no = int(input("Enter the number : "))
    summation = sumcube(no)
    print(summation)

if __name__ == "__main__":
    main()
