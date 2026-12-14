def reverse_string(n):
    if len(n)==0:
        return n
    return reverse_string(n[1:])+n[0]
text=input("Enter a text")
result=reverse_string(text)
print("Original text:",text)
print("Reversed text:",result)