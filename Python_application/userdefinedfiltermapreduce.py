
def checkeven(no):
    return (no % 2 == 0)

def increment(no):
    return no+1

def addition(a,b):
    return a+b

def filterX(task, elements):
    result = []
    
    for no in elements:
        ret = task(no)
        
        if ret == True:
            result.append(no)
    
    return result

def mapX(task, elements):
    result = []
    
    for no in elements:
        result.append(task(no))
        
    return result
#[3,5,7,9]
def reduceX(task, elements):
    ret = 0
    for no in elements:
        ret = task(ret,no)
    return ret

def main():
    data = [1,2,3,4,5,6,7,8,9]
    
    print("Input data",data)
    
    fdata = list(filterX(checkeven, data)) #1st parameter tell waht to do 2nd paramaeter tell on what to work
    print("Data after filter",fdata)#2,4,6,8
    
    mdata = list(mapX(increment,fdata))
    print("Data after reduce",mdata)#3,5,7,9

    rdata = reduceX(addition, mdata)
    print("data after reduce",rdata)
if __name__ == "__main__":
    main()