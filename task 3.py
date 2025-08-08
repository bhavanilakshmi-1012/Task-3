import re
import os

input_file = "sample_text.txt"
output_file = "extracted_emails.txt"


if not os.path.exists(input_file):
    with open(input_file, "w") as file:
        file.write("""
        Hello, here are some emails:
        john.doe@example.com
        contact@mywebsite.org
        support123@test.co.in
        """)
    print(f"Created '{input_file}' with sample data.")


with open(input_file, "r") as file:
    text = file.read()


emails = re.findall(r"[a-zA-Z0-9_.+-]+@[a-zA-Z0-9-]+\.[a-zA-Z0-9-.]+", text)


with open(output_file, "w") as file:
    for email in emails:
        file.write(email + "\n")

print(f"✅ Extracted {len(emails)} email(s) and saved to {output_file}.")
