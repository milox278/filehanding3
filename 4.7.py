###
# Counts vowels in user input
#
import re

text = input("Enter text: ")

# Wzorzec szuka samogłosek (a, e, i, o, u, y) - małych i dużych
# Flaga re.IGNORECASE też by zadziałała, ale tu wpisujemy ręcznie
pattern = r'[aeiouyAEIOUY]'

vowels = re.findall(pattern, text)
print(f"Number of vowels: {len(vowels)}")