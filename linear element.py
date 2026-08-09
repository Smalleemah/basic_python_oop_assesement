def find_item(target_list, target):
    for item in target_list:
        if item == target:
            return True

    return False


numbers = [10, 20, 30, 40, 50]

print(find_item(numbers, 30))
print(find_item(numbers, 25))
