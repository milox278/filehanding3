###
# Reads the entire contents of a file
#
def read_from_file(name):
    with open(name, 'r') as file:
        content = file.read()
    return content

# reads the entire file and splits lines into array
file_content = read_from_file('car_park.txt')
file_lines = file_content.splitlines()

# calculates the total number of cars parked
total = 0

# Pętla przechodzi przez każdą linię z listy
for line in file_lines:
    # --- TU BYŁY LUKI ---
    # Musimy zamienić tekst (line) na liczbę całkowitą (int),
    # żeby móc ją dodać do sumy.
    total += int(line)

print('Total cars parked:', total)