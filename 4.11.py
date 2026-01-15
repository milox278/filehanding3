###
# Saves powers of numbers 1-100 to a file
#

output_file = 'powers.txt'

with open(output_file, 'w') as file:
    for i in range(1, 101):
        # Format: liczba, kwadrat, sześcian
        line = f"{i},{i**2},{i**3}\n"
        file.write(line)
        print(line.strip()) # Opcjonalnie wypisuje na ekran

print(f"Data saved to {output_file}")