# and
# not
# or
high_income = True
good_credit = False
student = False
if (high_income or good_credit) and not student:
    message = "eligible"
else:
    message = "not eligible"
print(message)
