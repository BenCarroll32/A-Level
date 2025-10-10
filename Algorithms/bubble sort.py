import os, random, time

def bubbleSort(data):
    sorted = False
    while sorted == False:
        sorted = True
        for i in range(len(data) - 1):
            if data[i] > data[i + 1]:
                temp = data[i + 1]
                data[i + 1] = data[i]
                data [i] = temp
                sorted = False
        
                os.system("clear")
                print(data)
                time.sleep(0.5)
        
    return data
    
# while True:
#     data = [random.randint(0,320) for i in range(16)]
#     os.system("clear")
#     print("sort data? (y / n)")
#     yN = input()
#     if yN == "y":
#         print("unsorted data:")
#         print(data)
#         print("sorted data:")
#         print(bubbleSort(data))
#         input()

data = [random.randint(0,320) for i in range(16)]
i = 0
while data[0] != 0 or data[15] != 320:
    data = [random.randint(0,320) for i in range(16)]
    i += 1
    print(i)
    print(bubbleSort(data))
    