numbers = [1, 2, 3, 4, 5, 6, 8]

result = len(list(filter(lambda x: x % 2 == 0, numbers)))

print("Count of even numbers:", result)