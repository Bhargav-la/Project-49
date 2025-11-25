def powerof8(number):
    if number == 0:
        return False
    
    while number % 8 == 0:
        number = number // 8
    return number == 1

number = int(input("Enter a number:"))
if powerof8(number):
    print(number,"number is power of 8")
else:
    print(number,"number is not power of 8")