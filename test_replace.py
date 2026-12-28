
from main import replace_pdf

file_path = "data/documents/employee_policy.pdf"

count = replace_pdf(file_path)

print("Replacement successful!")
print("New chunks:", count)
