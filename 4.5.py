###
# Module to extract email details using Regex
#
import re

def email_sender(text):
    # Szuka wzorca From: ...
    match = re.search(r"From:\s*([^<\n]+|<[^>]+>)", text)
    return match.group(1).strip() if match else "Unknown"

def email_recipient(text):
    # Szuka wzorca To: ...
    match = re.search(r"To:\s*([^<\n]+|<[^>]+>)", text)
    return match.group(1).strip() if match else "Unknown"

def email_subject(text):
    # Szuka tematu
    match = re.search(r"Subject:\s*(.+)", text)
    return match.group(1).strip() if match else "No Subject"

def email_body(text):
    # Zakładamy, że ciało jest po pustej linii (standard e-maila)
    parts = text.split('\n\n', 1)
    if len(parts) > 1:
        return parts[1].strip()
    return ""

# Główna część programu
file_name = 'email.txt'

try:
    with open(file_name, 'r') as file:
        content = file.read()
        
        print("Sender:", email_sender(content))
        print("Recipient:", email_recipient(content))
        print("Subject:", email_subject(content))
        print("Body:", email_body(content))

except FileNotFoundError:
    print("File email.txt not found.")