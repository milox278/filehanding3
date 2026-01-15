###
# Prints the content of a file 5 lines at a time
#

file_name = 'it_company.csv'

try:
    with open(file_name, 'r') as file:
        lines = file.readlines()
        
        # Pętla przeskakuje co 5 linii (0, 5, 10...)
        for i in range(0, len(lines), 5):
            # Wybieramy kawałek 5 linii
            chunk = lines[i : i + 5]
            
            # Wypisujemy te linie
            for line in chunk:
                print(line, end="")
            
            # Czekamy na wciśnięcie Enter
            input("\nPress Enter key...")
            
except FileNotFoundError:
    print(f"File {file_name} not found.")