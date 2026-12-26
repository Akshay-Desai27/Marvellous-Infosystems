import os
import time

def sumcube(num):
    result = 0
    
    print("Pid is :",os.getpid())
    for i in range(1,num+1):
        result = result + (i**3)
    
    return result
    
    
def main():
    
    start_time = time.perf_counter()
    
    data = [10000000, 20000000, 30000000, 40000000]
    result = []
    
    for no in data:
        ret = sumcube(no)
        result.append(ret)
        
    print(result)
    
    
    end_time = time.perf_counter()
    
    print(f"time required {end_time-start_time:.4f}")

if __name__ == "__main__":
    main()
