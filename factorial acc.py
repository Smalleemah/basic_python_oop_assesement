def calculate_factorial(n):
    result = 1

    for number in range(1, n + 1):
        result = result * number

    return result


print(calculate_factorial(5))
print(calculate_factorial(0))
print(calculate_factorial(1))
