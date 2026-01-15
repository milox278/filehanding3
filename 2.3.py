###
# Makes a copy of a text file
#

# file names
original_file = 'healthy_lifestyle.txt'
target_file = 'copy_healthy_lifestyle.txt'

# read the content of the original file
# Otwieramy oryginał w trybie odczytu ('r')
with open(original_file, 'r') as file:
    content = file.read()

# write the content to the target file (copy)
# Otwieramy (tworzymy) plik docelowy w trybie zapisu ('w')
with open(target_file, 'w') as file:
    file.write(content)
    
print("Kopiowanie zakończone sukcesem!")