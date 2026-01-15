###
# Calculates statistics for a text file
#

file_name = input("Enter the file name: ")

try:
    with open(file_name, 'r', encoding='utf-8') as file:
        content = file.read()
        
        # Liczenie linii (dzielimy po znakach nowej linii)
        num_lines = len(content.splitlines())
        
        # Liczenie znaków (po prostu długość całego tekstu)
        num_chars = len(content)
        
        # Liczenie słów (dzielimy po białych znakach/spacjach)
        num_words = len(content.split())
        
        print(f"File name: {file_name}")
        print(f"Number of lines: {num_lines}")
        print(f"Number of characters: {num_chars}")
        print(f"Number of words: {num_words}")

except FileNotFoundError:
    print("File does not exist. Please check the name.")