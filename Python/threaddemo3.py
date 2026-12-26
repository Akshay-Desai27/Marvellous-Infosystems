import threading

def demo():
    print("Inside demo :",threading.get_ident())#to get the unique id of the thread

def main():
    print("Inside main :",threading.get_ident())#to get the unique id of the thread
    t1 = threading.Thread(target=demo)
    t1.start()
    
    
if __name__ == "__main__":
    main()