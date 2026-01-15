# Otwieramy plik 'countries.txt' w trybie odczytu ('r')
with open('countries.txt', 'r') as file:
    numer = 1  # Tworzymy zmienną pomocniczą do liczenia, zaczynamy od 1
    
    # Pętla czyta plik linia po linii
    for line in file:
        # Wypisujemy numer, kropkę i treść linii.
        # end="" sprawia, że print nie dodaje dodatkowego entera (bo linia z pliku już go ma)
        print(f"{numer}. {line}", end="")
        
        numer += 1  # Zwiększamy numer o 1 dla kolejnego obiegu pętli