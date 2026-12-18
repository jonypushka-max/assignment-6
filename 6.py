text = input()
result = ''.join(char for char in text if not char.isdigit())

print(result)