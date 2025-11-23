import csv

file_path = 'C:/Users/user/Desktop/sem 3/b.tech sem-3/pwp/data.csv'

with open(file_path) as csvfile:
    reader = csv.reader(csvfile)
    for row in reader:
        print(row)
