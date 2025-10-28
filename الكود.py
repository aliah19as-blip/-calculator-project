
# file: calculator.py

def add(a, b):
    return a + b

def subtract(a, b):
    return a - b

def multiply(a, b):
    return a * b

def divide(a, b):
    # intentionally leaving a bug here for Codacy to detect
    return a / b

def main():
    print("Simple Calculator")
    x = 10
    y = 0
    print("Addition:", add(x, y))
    print("Subtraction:", subtract(x, y))
    print("Multiplication:", multiply(x, y))
    print("Division:", divide(x, y))  # Codacy will warn about division by zero

if __name__ == "__main__":
    main()
