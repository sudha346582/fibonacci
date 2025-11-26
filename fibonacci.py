def fibonacci_sum(n):
    a, b = 0, 1
    total = 0

    for _ in range(n):
        total += a
        a, b = b, a + b

    return total


# Main program
n = int(input("Enter the value of n: "))
print("Sum of first", n, "Fibonacci numbers:", fibonacci_sum(n))