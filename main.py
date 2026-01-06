num = int(input("Enter the number: "))
n = int(input("Enter the value of n: "))

for i in range(1, n + 1):
    print(f"{num}^{i} = {num ** i}")
print("This is ",n,"to the power of",num)
