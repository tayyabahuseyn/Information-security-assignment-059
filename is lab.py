# q1
list1 = input("Enter elements of list1 (space separated): ").split()
list2 = input("Enter elements of list2 (space separated): ").split()

merged = list1 + list2
merged.sort()

print("Merged and sorted list:", merged)

# q2
print("Smallest number is:", min(merged))
print("Largest number is:", max(merged))




#q3
birthdays = {
    "Albert Einstein": "03/14/1879",
    "Benjamin Franklin": "01/17/1706",
    "Ada Lovelace": "12/10/1815",
    "Marie Curie": "11/07/1867",
    "Alan Turing": "06/23/1912"
}

print("We know the birthdays of:")
for name in birthdays:
    print(name)

person = input("Who's birthday do you want to look up? ")

if person in birthdays:
    print(person, "'s birthday is", birthdays[person])
else:
    print("Sorry, that name is not in the dictionary.")





#q4
sample_dict = {
    "name": "Kelly",
    "age": 25,
    "salary": 8000,
    "city": "New york"
}

keys = ["name", "salary"]

new_dict = {k: sample_dict[k] for k in keys}
print("New dictionary:", new_dict)

