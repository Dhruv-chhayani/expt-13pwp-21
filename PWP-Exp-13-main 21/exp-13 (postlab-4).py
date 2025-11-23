file1 = r'C:/Users/user/Desktop/sem 3/b.tech sem-3/pwp/example.txt'
file2 = r'C:/Users/user/Desktop/sem 3/b.tech sem-3/pwp/example2.txt'
merged = r'C:/Users/user/Desktop/sem 3/b.tech sem-3/pwp/merged.txt'

with open(file1, "r") as f1, open(file2, "r") as f2, open(merged, "w") as f3:
    f3.write(f1.read())
    f3.write("\n")
    f3.write(f2.read())

print("Files merged into merged.txt")
