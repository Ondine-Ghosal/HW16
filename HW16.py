a = int(input("Enter 'a' for a*b : "))
b = int(input("Enter 'b' for a*b : "))

result = a * b
print("1 iteration:", result)

def is_power_of_two(n):
    if n <= 0:
        return False
    return (n & (n - 1)) == 0

if is_power_of_two(result):
    print(f"{result} is a power of 2.")
else:
    print(f"{result} is not a power of 2.")

print("N iteration:", result)
