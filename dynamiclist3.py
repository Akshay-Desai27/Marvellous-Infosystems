
    
def main():
    data = []

    size = input("Enter the number of elements :")

   5 print("Please enter the elements")

    for i in range(size):
        no = int(input("Enter the number's"))
        data.append(no)
    
    for x in data:
        sum = sum + x
        
    print("Summation is :",sum)

if __name__=="__main__":
    main()