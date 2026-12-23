# Pradip : Write a program to check the if the number is divisible by 11 or not

n = int(input("Enter the number : "))
a = n // 11

if (n % 11 == 0):
    print(f"The number {n} is divisible by 11")
    print(f"{n } / 11 = {a}")
else: 
    print(f"The number {n} is not divisible by 11")