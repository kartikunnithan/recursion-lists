def reverse_num(n,reversed_number=0):
    if n==0:
        return reversed_number
    last_digit=n%10
    reversed_number=reversed_number*10+last_digit
    return reverse_num(n//10,reversed_number)
number=int(input("Enter the number to reverse:"))
result=reverse_num(number)
print("Original Number:",number)
print("Reversed number:",result)