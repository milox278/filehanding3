###
# Prints filenames with 4-character extensions
#
import re

try:
    with open('files.txt', 'r') as file:
        for line in file:
            filename = line.strip()
            
            # Regex: kropka \., potem dokładnie 4 znaki alfanumeryczne \w{4}, potem koniec linii $
            if re.search(r'\.\w{4}$', filename):
                print(filename)

except FileNotFoundError:
    print("File files.txt not found.")