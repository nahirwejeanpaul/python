successful = False
for number in range(3):
    message = "missing"
    print(message)
    if successful:
        message = "successful"
        print(message)
        break
else:
    message = "tried 3 times and failed"
    print(message)
