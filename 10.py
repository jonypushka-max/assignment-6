words = input().split()

if words:
    print(max(words, key=len))