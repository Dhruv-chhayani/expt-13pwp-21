file_path = r'C:/Users/user/Desktop/sem 3/b.tech sem-3/pwp/example.txt'

with open(file_path, "r") as f:
    text = f.read()

line_count = text.count("\n") + 1 if text else 0
word_count = len(text.split())
char_count = len(text)

print(f"Lines: {line_count}")
print(f"Words: {word_count}")
print(f"Characters: {char_count}")
