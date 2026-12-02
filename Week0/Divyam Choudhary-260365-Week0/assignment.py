# assignment.py

# 1. Variables and printing
name = "Divyam"
print("Hello,", name)

# 2. A function that checks even or odd
def check_even_odd(n):
    if n % 2 == 0:
        return "even"
    return "odd"

# 3. Take input from the user
num = int(input("Enter a number: "))
print(num, "is", check_even_odd(num))

# 4. A loop: multiplication table
for i in range(1, 11):
    print(num, "x", i, "=", num * i)

# 5. A list: sum and maximum
marks = [78, 85, 92, 66, 88]
print("Total:", sum(marks))
print("Highest:", max(marks))
print("Average:", sum(marks) / len(marks))
