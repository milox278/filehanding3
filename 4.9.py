###
# Prints Graphic Designers using csv module
#
import csv

file_name = 'it_company.csv'

print("GRAPHIC DESIGNERS")
print("=================")

try:
    with open(file_name, 'r') as csvfile:
        # Zakładamy, że plik ma nagłówki. Jeśli nie, użyj csv.reader i indeksów.
        reader = csv.DictReader(csvfile)
        
        for row in reader:
            # Sprawdź, czy nazwy kolumn w Twoim pliku są takie same (wielkość liter ma znaczenie!)
            if row['JobTitle'] == 'Graphic Designer':
                print(f"{row['FirstName']} {row['LastName']},{row['Email']}")

except FileNotFoundError:
    print("File it_company.csv not found.")
except KeyError:
    print("Check column names in CSV (expected: FirstName, LastName, JobTitle, Email)")