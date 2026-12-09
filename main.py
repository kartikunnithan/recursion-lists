def find_largest(number):
    if len(number)==1:
        return number[0]
    largest_number=find_largest(number[1:])
    if number[0]>largest_number:
        return number[0]
    else:
        return largest_number
size=int(input("Enter the number of elements in your lists:"))
numbers=[]
for i in range(size):
    value=int(input("Enter number:"))
    numbers.append(value)
print(f"The original list:",numbers)
if len(numbers)==0:
    print("The list is empty")
else:
    result=find_largest(numbers)
    print("The largest number is:",result)
    