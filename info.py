# Simple Personal Info Formatter

print("=== Personal Information Formatter ===")
print("Please enter your details below:\n")

# Get user input
name = input("Enter your name: ")
age = input("Enter your age: ")
height = input("Enter your height: ")

# Display formatted output
print("\n" + "="*40)
print("          PERSONAL INFORMATION")
print("="*40)
print(f"Name:   {name}")
print(f"Age:    {age} years old")
print(f"Height: {height}")
print("="*40)