text = input().lower()
vowels = set("aeiou")
count = sum(char.isalpha() and char not in vowels for char in text)

print(f"Consonants = {count}")