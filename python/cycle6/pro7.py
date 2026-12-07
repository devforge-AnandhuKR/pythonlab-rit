import csv


data = {
    'Name': ['Anu', 'Arun', 'Amal'],
    'Age': [20, 21, 19],
    'Course': ['BCA', 'BSc', 'BCom']
}


with open("student.csv", "w", newline="") as f:
    writer = csv.writer(f)

    
    writer.writerow(data.keys())

   
    writer.writerows(zip(*data.values()))

print("Data written successfully!")


with open("student.csv", "r") as f:
    reader = csv.reader(f)

    
    print("\nCSV File Contents:")
    for row in reader:
        print(row)
