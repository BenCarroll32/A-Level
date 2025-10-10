import os


#linear search
def linearSearch(data, item):
    for i in range(len(data)):
        if data[i] == item:
            return True , i
        
    return False, None
    
file = open("wordle words.txt", "r")
data = file.read()
data = data.split()


while True:
    os.system("clear")
    print("what do you want to find?")
    item = input()
    result, location = linearSearch(data, item)
    if result == True:
        print("item found at location", location)
        input()
    else:
        print("item not found, location", location)
        input()
    