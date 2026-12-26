import multiprocessing
import os

def sumeven():
    print("Sumeven Process started with pid :",os.getpid())
    print("pid of parent of sumeven is :",os.getppid())


def sumodd():
    print("sumodd Process started with pid :",os.getpid())
    print("pid of parent of sumodd is :",os.getppid())
    
    
def main():
    
    print("Main Process started with pid ....:",os.getpid())
    print("pid of prarent process of main process ....:",os.getppid())
    
    t1 = multiprocessing.Process(target=sumeven)
    t2 = multiprocessing.Process(target=sumodd)
    
    
    t1.start()
    t2.start()
    
    t1.join()
    t2.join()
    
    print("Main process terminated....")
    
if __name__ == "__main__":
    main()