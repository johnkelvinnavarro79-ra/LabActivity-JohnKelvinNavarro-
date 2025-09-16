def gcd(a, b):
    if b == 0:
        return a
    return gcd(b, a % b)

def lcm(a, b):
    return (a * b) // gcd(a, b)

x = int(input("Enter a value for x: "))
y = int(input("Enter a value for y: "))

if x <= 0 or y <= 0:
    print("value must be positiveS")
else:
    print(f"The LCM of {x} and {y} is = {lcm(x, y)}")
