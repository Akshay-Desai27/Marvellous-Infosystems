import marvellouslist
     
def main():
    data = []

    size = input("Enter the number of elements :")

    print("Please enter the elements")

    for i in range(size):
        no = int(input("Enter the number's"))
        data.append(no)
        
    answer = marvellouslist.summation(data)
    print("sum is",answer)

if __name__ == "__main__":
    main()