try:
    number = int(input("Enter a number."))
    print("The nummber is", number)
except ValueError as ex:
    print("Exception:", ex)

