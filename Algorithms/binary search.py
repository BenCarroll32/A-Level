import os


#linear search
def binarySearch(data, item : int):
    left = 0
    right = len(data) - 1
    while left <= right:
        mid = (left + right) // 2
        if item == data [mid]:
            return True, mid
        elif item > data[mid]:
            left = mid + 1
            mid = (left + right) // 2
        elif item < data[mid]:
            right = mid - 1
            mid = (left + right) // 2
            
    return False, None
    
data = list(range(1,2025))


while True:
    os.system("clear")
    print("what do you want to find?")
    item = int(input())
    result, location = binarySearch(data, item)
    if result == True:
        print("item found at location", location)
        input()
    else:
        print("item not found, location", location)
        input()