###
# Filters clothing by price and stock
#
import csv

file_name = 'clothing.csv'

try:
    with open(file_name, 'r') as csvfile:
        reader = csv.DictReader(csvfile)
        
        for row in reader:
            price = float(row['Price'])
            stock = int(row['Stock'])
            
            if price < 60 and stock < 40:
                print(f"{row['Product']} - Price: {price}, Stock: {stock}")

except FileNotFoundError:
    print("File clothing.csv not found.")