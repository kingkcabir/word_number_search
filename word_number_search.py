
prompt = input("Enter some words or numbers: ")

search = input("Enter a word or number to search for: ")

count = prompt.count(search)

if search in prompt:
    print(f"{search} appears {count} time(s) in the prompt.")
elif search.isdigit() and search in prompt.split():
    print(f"{search} found as a separate number in the prompt.")
else:
    print(f"{search} not found in the prompt.")