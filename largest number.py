first = int(input("Enter your first number: "))
second = int(input("Enter your second number: "))
third = int(input("Enter your third number: "))

if first > second and first > third:
    print(first, "is the largest number")

elif second > first and second > third:
    print(second, "is the largest number")

else:
    print(third, "is the largest number")

