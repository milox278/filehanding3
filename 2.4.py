###
# Saves to a file a list of employees working at a specified position.
#

# file names
employees_file = 'it_company.csv'      # Plik, z którego czytamy (sprawdź czy masz .csv czy .txt!)
position_file = 'software_engineer.txt' # Plik, do którego zapisujemy

# Position
job_title = 'Software Engineer'

# write selected employees to a file
# Otwieramy plik źródłowy do ODCZYTU ('r')
with open(employees_file, 'r') as read_file:
    # Wewnątrz otwieramy drugi plik do ZAPISU ('w')
    with open(position_file, 'w') as write_file:
        
        # Pętla po wszystkich liniach pliku źródłowego
        for line in read_file:
            
            # Sprawdzamy, czy nazwa stanowiska jest w tej linii
            if job_title in line:
                # Jeśli tak, zapisujemy tę linię do nowego pliku
                write_file.write(line)

print("Dane zostały przefiltrowane i zapisane.")