customer = {
    "names": "jhon",
    "age": "30 year old",
    "is verfied": True

}  # this is an empty dictionary
phone = input("phone:")
digits_mapping = {
    "1": "one",
    "2": "two",
    "3": "three"
}
output = ""
for num in phone:
    output += digits_mapping.get(num, "!!") + ""
    print(output)
