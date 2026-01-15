###
# Prints employees employed in a specified position.
#

# Employee List
file_name = 'it_company.txt'

# Position
job_title = 'Software Engineer'

# Licznik do numerowania wyników (zaczynamy od 1)
count = 1

with open(file_name, 'r') as file:
    for line in file:
        # Sprawdzamy, czy szukane stanowisko (job_title) znajduje się w treści linii
        if job_title in line:
            # Jeśli tak, wypisujemy numer i linię
            print(f"{count}. {line}", end="")
            count += 1