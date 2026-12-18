text = input().lower()
vowels = set("aeiou")
count = sum(char in vowels for char in text)

print(f"Vowels = {count}")