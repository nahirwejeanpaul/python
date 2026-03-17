message = input(">")
words = message.split(' ')
emojis = {
    ":)": ":smiley:",
    ":(": ":disappointed:"
}
output = ""
for word in words:
    output += emojis.get(word, word) + " "
    print(output)
