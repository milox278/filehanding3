# Licznik wszystkich słów, na początku zero
total_words = 0

# Otwieramy plik do odczytu
with open('pets.txt', 'r') as file:
    # Czytamy plik linia po linii
    for line in file:
        # 1. Wypisujemy treść linii na ekran (zgodnie z poleceniem)
        print(line, end="")
        
        # 2. Dzielimy linię na listę słów za pomocą split()
        # Np. "Cats have staff" zamieni się na ['Cats', 'have', 'staff']
        words_list = line.split()
        
        # 3. Liczymy ile elementów jest na tej liście (len) i dodajemy do sumy
        total_words += len(words_list)

# Na samym końcu wypisujemy wynik
print("\n")  # (opcjonalnie) pusty wiersz dla czytelności
print("Total number of words:", total_words)