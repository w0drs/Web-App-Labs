import csv

adult_total = 0
pensioner_total = 0
child_total = 0

with open('products.csv', 'r', encoding='utf-8') as file:
    reader = csv.reader(file)
    next(reader)

    for row in reader:
        if len(row) >= 4:
            adult_total += float(row[1])
            pensioner_total += float(row[2])
            child_total += float(row[3])

print(f"{adult_total:.2f} {pensioner_total:.2f} {child_total:.2f}")