import multiprocessing
import time
import os

def sumcube(num):
    result = 0
    print("PID is : ",os.getpid())
    for i in range(1,num+1):
        result = result + (i**3)
    
    return result
    
    
def main():
    print("PID of main process is ", os.getpid())
    start_time = time.perf_counter()
    
    data = [10000000, 20000000, 30000000, 40000000]
    result = []
    
    pobj = multiprocessing.Pool()
    
    result = pobj.map(sumcube , data)
    
    pobj.close()
    pobj.join()
    
    end_time = time.perf_counter()
    print(result)
    print(f"time required {end_time-start_time:.4f}")

if __name__ == "__main__":
    main()
