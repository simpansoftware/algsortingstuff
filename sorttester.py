import time
import random

def bubblesort(array):
    swaps = 0
    comparisons = 0
    length = len(array)

    for i in range(length):
        swapped = False

        for j in range(0, length-i-1):
            comparisons += 1
            if array[j] > array[j+1]:
                array[j], array[j+1] = array[j+1], array[j]
                swaps += 1
                swapped = True

        if (swapped == False):
            break

    return array, swaps, comparisons

def gnomesort(array):
    n = len(array)
    comparisons = 0
    j = 0
    swaps = 0
    while j < n:
        if j == 0:
            j += 1
        else:
            comparisons += 1
            if array[j] >= array[j - 1]:
                j += 1
            else:
                array[j], array[j-1] = array[j-1], array[j]
                swaps += 1
                j -= 1
                if j == 0:
                    j = 1

    return array, swaps, comparisons

def bogosort(arr):
    swaps = 0
    comparisons = 0
    while True:
        sorted_flag = True
        for i in range(len(arr) - 1):
            comparisons += 1
            if arr[i] > arr[i + 1]:
                sorted_flag = False
                break
        
        if sorted_flag:
            break  

        n = len(arr)
        for i in range(n):
            r = random.randint(0, n - 1)
            swaps += 1
            arr[i], arr[r] = arr[r], arr[i]

    return arr, swaps, comparisons
        

print("sort tester")
time.sleep(1)
b = input("Pick sorting algorithm 1. Available sorting algorithms are:\nBubble sort, Gnome sort, Bogo sort\n> ")
c = input("Pick sorting algorithm 2. Available sorting algorithms are:\nBubble sort, Gnome sort, Bogo sort\n> ")
d = int(input("How big should the array be?\n> "))

temp = []
for i in range(d):
    temp.append(random.randrange(96515))

arrayone = temp.copy()
arraytwo = temp.copy()

swaps1 = 0
swaps2 = 0
arr1time = None
arr2time = None
if b.lower() == "bubble sort":
    start = time.perf_counter()
    arrayone, swaps1, comp1 = bubblesort(arrayone)
    arr1time = time.perf_counter() - start
if b.lower() == "gnome sort":
    start = time.perf_counter()
    arrayone, swaps1, comp1 = gnomesort(arrayone)
    arr1time = time.perf_counter() - start
if b.lower() == "bogo sort":
    start = time.perf_counter()
    arrayone, swaps1, comp1 = bogosort(arrayone)
    arr1time = time.perf_counter() - start
if c.lower() == "bubble sort":
    start = time.perf_counter()
    arraytwo, swaps2, comp2 = bubblesort(arraytwo)
    arr2time = time.perf_counter() - start
if c.lower() == "gnome sort":
    start = time.perf_counter()
    arraytwo, swaps2, comp2 = gnomesort(arraytwo)
    arr2time = time.perf_counter() - start
if c.lower() == "bogo sort":
    start = time.perf_counter()
    arraytwo, swaps2, comp2 = bogosort(arraytwo)
    arr2time = time.perf_counter() - start

print(f"Array one took: {arr1time} seconds, swaps/shuffles {swaps1}, comparisons {comp1}")
print(f"Array two took: {arr2time} seconds, swaps/shuffles {swaps2}, comparisons {comp2}")