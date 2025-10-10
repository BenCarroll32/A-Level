import random, os, time

def insertionSort(data):
    for i in range(1,len(data)):
        poi = i
        while poi > 0 and data[poi] < data[poi - 1]:
            temp = data[poi]
            data[poi] = data[poi - 1]
            data[poi - 1] = temp
            poi -= 1
            
        os.system("clear")
        print(data)
        time.sleep(0.5)
            
    return data
            

data = [random.randint(0,320) for i in range(16)]

print(data)
print(insertionSort(data))
