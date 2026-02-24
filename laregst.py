def find_largest(numbers):
    largest = numbers[0]
    for num in numbers:
        if num > largest:
            largest = num
    return largest
numbers=[11,22,33,44,55]
print( find_largest(numbers))

def find_smallest(numbers):
    smallest = numbers[0]
    for num in numbers:
        if num<smallest:
            smallest = num
    return smallest
numbers=(101,102,103,104,105)
print(find_smallest(numbers))