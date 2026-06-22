numbers = [5, 10, 300, 500, 2]

def min(array):
    smallest = array[0]
    for i in range(1, len(array)):
        if array[i] < smallest:
            smallest = array[i]

    return smallest

small = min(numbers)

print(small)



# Here we have implemented the min algorithm in python using a for loop, and if statements