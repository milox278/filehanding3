###
# Creates a shopping list based on product names
# entered from the keyboard.
#

# shopping list file name
shopping_list = 'shopping_list.txt'

# adds product name at the end of a shopping list
def add_product(file_name, product_name):
    # Używamy trybu 'a' (append), żeby dopisywać na końcu pliku
    with open(file_name, 'a') as file:
        # Zapisujemy nazwę produktu i dodajemy enter (\n)
        file.write(f"{product_name}\n")

# Takes next product name from the keyboard
product = ""
while product != "0":
    product = input('Enter product name (0 stops): ')
    
    if product == '0':
        # Jeśli wpisano 0, nie robimy nic (pętla while zaraz się zakończy)
        pass 
    else:
        # Jeśli wpisano produkt, wywołujemy funkcję zapisującą
        add_product(shopping_list, product)

print("Lista zakupów została zapisana/zaktualizowana.")