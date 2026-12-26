import multiprocessing
import time

def sumcube(num):
    result = 0
    
    for i in range(1,num+1):
        result = result + (i**3)
    
    return result
    
    
def main():
    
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
