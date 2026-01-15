###
# Splits books into files based on genre
#
import csv

input_file = 'books.csv'

def save_book_to_file(genre, book_info):
    # Tworzymy nazwę pliku, np. books_Fantasy.txt
    filename = f"books_{genre}.txt"
    
    # Tryb 'a' (append) żeby dopisywać kolejne książki
    with open(filename, 'a') as file:
        file.write(book_info + "\n")

try:
    with open(input_file, 'r') as csvfile:
        reader = csv.DictReader(csvfile)
        
        for row in reader:
            genre = row['Genre']
            # Tworzymy ładny opis książki do zapisania
            book_details = f"{row['Title']} by {row['Author']}"
            
            save_book_to_file(genre, book_details)
            
    print("Books have been sorted into genre files.")

except FileNotFoundError:
    print("File books.csv not found.")