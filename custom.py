import time
import random

def bubblesort(array):
    length = len(array)

    for i in range(length):
        swapped = False

        for j in range(0, length-i-1):

            if array[j] > array[j+1]:
                array[j], array[j+1] = array[j+1], array[j]
                swapped = True

        if (swapped == False):
            break

    return array

def gnomesort(array, n):
    n = len(array)
    j = 0
    while j < n:
        if j == 0:
            j += 1
        if array[j] >= array[j - 1]:
            j += 1
        else:
            array[j], array[j-1] = array[j-1], array[j]
            j -= 1

    return array

print("alg sorter")
time.sleep(1)
a = input("Enter your arrayay in this format: 13 7 5 6 etc etc.\n> ")
b = input("Pick sorting algorithm. Available sorting algorithms are:\nBubble sort, Gnome sort\n> ")

temp = [int(x) for x in a.split()]

if b.lower() == "bubble sort":
    print("sorted array is")
    print(bubblesort(temp))
if b.lower() == "gnome sort":
    print("sorted array is")
    print(gnomesort(temp))
