import csv

with open('data/phone_book.csv', mode='r') as csv_file:
    csv_reader = csv.reader(csv_file)
    next(csv_reader)  # تخطي الهيدر
    for row in csv_reader:
        last_name = row[1]
        phone_number = row[2]
        print(f"{last_name}: {phone_number}")


