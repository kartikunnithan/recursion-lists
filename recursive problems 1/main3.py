def is_power_of_4(n):
    if n==1:
        return True
    if n<=0:
        return False
    if n%4!=0:
        return False
    return is_power_of_4(n//4)
number=int(input("Enter a number:"))
result=is_power_of_4(number)
if result:
    print("Is a power of 4")
else:
    print("Not a power if 4")