import random, os, time

def merge(a, b):
    mergedData = []
    
    while len(a) > 0 and len(b) > 0:
        if a[0] < b[0]:
            mergedData.append(a.pop(0))
        else:
            mergedData.append(b.pop(0))
            
    if len(a) > 0:
        mergedData += a
    else:
        mergedData += b
        
    return mergedData
            

def mergeSort(data):
    if len(data) == 1:
        return data
    
    mid = len(data) // 2
    left = mergeSort(data[:mid])
    right = mergeSort(data[mid:])
    
    print(data)
    time.sleep(0.5)
    
    return merge(left, right)    


data = [random.randint(0,320)for a in range(16)]

os.system("clear")
print(mergeSort(data))