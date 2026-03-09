import os, time, random

def quickSort(data, left, right):
    #base case - this would happen if there was 1 or fewer items
    if left < right:
        #partition and find location of pivot after organising
        pivotIndex = partition(data, left, right)
        #recursively call to left - section is created by moving right to left of pivot position
        quickSort(data, left, pivotIndex - 1)
        #recursivelyt call to the right - section is created by moving left to right of pivot position
        quickSort(data, pivotIndex + 1, right)
    
    return data

def partition(data, left, right):
    #take the right most item as the pivot
    pivot = data[right]
    #intially set i to one less than the left pointer
    i = left - 1
    #create a loop to go through each item except the pivot
    for j in range(left, right):
        #check if data at j is less than pivot
        if data[j] < pivot:
            #if it is, increment i
            i += 1
            #swap data at data[i] and data[j]
            temp = data[i]
            #as we get more data items larger than the pivot, j will increase
            data[i] = data[j]
            #but i will not, allowing smaller items to jump back down left
            data[j] = temp
    #the location right of where i ends up is where the pivot should go
    temp = data[i + 1]
    #we swap the right location, where the pivot should go
    data[i + 1] = data[right]
    #and the item at the pivot's correct location
    data[right] = temp
    #return i + 1 so the main procedure knows where the pivot now is
    return i + 1
        


while True:
    dataToSort = [random.randint(0,320) for i in range(32)]
    os.system("clear")
    print("Unsorted Data:")
    print(dataToSort)
    print("Sorted Data")
    print(quickSort(dataToSort, 0, 31))
    input()