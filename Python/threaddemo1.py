import threading

def main():
    print("Inside main :",threading.get_ident())#to get the unique id of the thread

if __name__ == "__main__":
    main()