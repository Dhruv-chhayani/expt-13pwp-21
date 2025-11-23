file_path = r'C:/Users/user/Desktop/sem 3/b.tech sem-3/pwp/example.txt'

lines_list = []
with open(file_path, "r") as f:
    for line in f:
        lines_list.append(line.strip())

print("List of lines:", lines_list)
