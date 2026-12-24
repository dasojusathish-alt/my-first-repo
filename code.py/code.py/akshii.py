def decimal_to_binary(n):
    if n == 0:
        return "0"
    bits = ""
    while n > 0:
        bits = str(n % 2) + bits
        n //= 2
    return bits

def binary_to_decimal(b):
    decimal = 0
    for digit in b:
        decimal = decimal * 2 + int(digit)
    return decimal

if __name__ == "__main__":
    num = 13
    binary = decimal_to_binary(num)
    print(f"{num} in binary is {binary}")
    print(f"{binary} back to decimal is {binary_to_decimal(binary)}")