first, operator, second = input().split()
a = float(first)
b = float(second)

if operator == "+":
    result = a + b
elif operator == "-":
    result = a - b
elif operator == "*":
    result = a * b
elif operator == "/":
    result = a / b

if result == int(result):
    print(int(result))
else:
    print(result)