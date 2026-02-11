def powerof2(number):
    if number == 0:
        return 0
    if ((number & (~(number - 1))) == number):
        return 1
    return 0


number = int(input("Enter a number: "))

if powerof2(number) == 1:
    print("the is of power of 2.")

else:
    print("the is not of power of 2.")