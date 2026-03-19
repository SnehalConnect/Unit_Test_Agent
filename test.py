# Simple Python Program

def greet(name):
    return f"Hello, {name}! Welcome to Python."

def calculate_sum(n):
    total = 0
    for i in range(1, n + 1):
        total += i
    return total

def main():
    # Taking user input
    name = input("Enter your name: ")
    number = int(input("Enter a number: "))

    # Calling functions
    message = greet(name)
    total = calculate_sum(number)

    # Display results
    print(message)
    print(f"The sum of numbers from 1 to {number} is {total}.")

# Run the program
if __name__ == "__main__":
    main()