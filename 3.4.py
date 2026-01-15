###
# Calculates the total value of money spent
#
import re # importujemy moduł do wyrażeń regularnych

# file name with shopping report
email_file = 'report.txt'

# read the content of email
# WAŻNE: Dodajemy encoding='utf-8', żeby Python zrozumiał znak €
with open(email_file, 'r', encoding='utf-8') as file:
    email = file.read()

# regular expression pattern for amounts
# '\d+' oznacza: znajdź jeden lub więcej cyfr obok siebie (czyli liczby całkowite)
pattern = '\d+'

# extract numbers from email
# funkcja findall zwraca listę wszystkich znalezionych liczb (jako napisy)
amounts = re.findall(pattern, email)

# calculate the total purchases
total = 0
for amount in amounts:
    # Musimy zamienić napis na liczbę (int), żeby dodać
    total += int(amount)

# print result
print(f"Total money spent: {total}")