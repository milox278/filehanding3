# Program to write movie details to a text file

# Zmienne z danymi o filmie
movie_title = "Inception"
director = "Christopher Nolan"
lead_actor = "Leonardo DiCaprio"

# Nazwa pliku, który zostanie stworzony
file_name = 'movie_details.txt'

# Otwieramy plik w trybie zapisu ('w' - write)
# Jeśli plik nie istnieje, Python go stworzy.
with open(file_name, 'w') as file:
    file.write(f"Movie Title: {movie_title}\n")
    file.write(f"Director: {director}\n")
    file.write(f"Lead Actor: {lead_actor}\n")

print(f"Movie details have been written to {file_name}.")