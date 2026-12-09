def calculate_sum(numbers):
    if len(numbers)==0:
        return 0
    first_number=numbers[0]
    remaining_num=numbers[1:]
    remaining_sum=calculate_sum(remaining_num)
    total=first_number+remaining_sum
    return total
size=int(input("Enter the number of elemnents in ypur array:"))
numbers=[]
for i in range(size):
    value=int(input("enter number"))
    numbers.append(value)
print("\nThe numers entered are:",numbers)
if len(numbers)==0:
    print("The list is empty.")
else:
    result=calculate_sum(numbers)
    print("the sum of the numbers is:", result)