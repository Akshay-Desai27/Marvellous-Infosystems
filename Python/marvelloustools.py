def filterX(task, elements):
    result = []
    
    for no in elements:
        ret = task(no)
        
        if (ret == "true"):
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
