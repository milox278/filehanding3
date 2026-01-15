###
# Checks the correctness of username and password
#
import re

# read username and password from keyboard
username = input("Enter username: ")
password = input("Enter password: ")

# pattern (criteria) for username and password
# Wymagania: tylko małe litery [a-z], minimum 6 znaków {6,}
username_pattern = '^[a-z]{6,}$'

# Wymagania: litery (małe i duże), cyfry i podkreślnik [a-zA-Z0-9_]
# minimum 8 znaków {8,}
password_pattern = '^[a-zA-Z0-9_]{8,}$'

# check if username and password are ok
# Funkcja re.match sprawdza, czy tekst pasuje do wzorca
username_match = re.match(username_pattern, username)
password_match = re.match(password_pattern, password)

# print results
if username_match and password_match:
    print("Dane są poprawne (Correct).")
else:
    print("Błędny login lub hasło (Invalid).")