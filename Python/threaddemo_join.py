import time
import threading

def sumeven(no):
    sum = 0
    print("Sumeven thread started....")
    for i in range(2,no,2):
        sum = sum+i

    print("Sum of even elements", sum)


def sumodd(no):
    sum = 0
    print("sumodd thread started....")
    for i in range(1,no,2):
        sum = sum+i 

    print("Sum of odd elements", sum)

def main():
    
    print("Main thread started....")
    
    start_time = time.perf_counter()
    t1 = threading.Thread(target=sumeven , args=(90000000,))
    t2 = threading.Thread(target=sumodd , args=(90000000,))
    
    
    t1.start()
    t2.start()
    
    t1.join()
    t2.join()
    
    end_time = time.perf_counter()

    print(f"Time required : {end_time-start_time :.4f}")
    print("Main thread terminated....")
    
if __name__ == "__main__":
    main()