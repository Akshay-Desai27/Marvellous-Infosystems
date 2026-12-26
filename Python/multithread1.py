#serial processing

def add(a,b):
    ans = a+b
    print("Addition is :",ans)
    
def sub(a,b):
    ans = a-b
    print("Substraction is :",ans)
    
def main():
    print("main thread started :")
    
    add(11,10)
    sub(11,10)
    
    print("main thread terminated :")

if __name__ == "__main__":
    main()