def find_maximum(numbers):
    largest = numbers[0]

    for number in numbers[1:]:
        if number > largest:
            largest = number

    return largest


numbers = [12, 5, 30, 8, 20]

print("Largest number:", find_maximum(numbers))
