import json
import csv
import math
import random
from datetime import date, timedelta

#Declaring variable of different types
age = 33                        #Integer
print(f"age: {age}")
height = 5.4                    #Float
print(f"height: {height}")
name = "Priyanka"               #String
print(f"name: {name}")
is_woman = True                 #Boolean
print(f"is_woman: {is_woman}")

#Arithmetic operations
a = 10
b = 5
c = a + b                       #Addition
print(f"c: {c}")
d = a - b                       #Subtraction
print(f"d: {d}")
e = a * b                       #Multiplication
print(f"e: {e}")
f = a / b                       #Division
print(f"f: {f}")
mod = a % b                     #Modulus
print(f"mod: {mod}")

#Function to perform arithmetic operations
def arithmetic_operations(a, b):
    addition = a + b
    subtraction = a - b
    multiplication = a * b
    division = a / b
    modulus = a % b
    return addition, subtraction, multiplication, division
result1 =arithmetic_operations(10, 20)
result2 = arithmetic_operations(20, 4)
print(f"Result1: {result1}")    
print(f"Result2: {result2}")

#Multiplication table using for loop and range function
for i in range(1, 11):
    for j in range(1, 11):
        print(i * j, end="\t")
    print()

#Temperature converter (celsius to fahrenheit and fahrenheit to celsius)
#temp = float(input("Enter temperature: "))
#unit = input("Enter unit (C for Celsius, F for Fahrenheit): ").upper()
#if unit == "C":
    #result = (temp * 9/5) + 32
    #print(f"Temperature in Fahrenheit: {result}°F")
#elif unit == "F":
    #celsius = (temp - 32) * 5/9
    #print(f"Temperature in Celsius: {celsius}°C")
#else:
    #print("Invalid unit. Please enter C or F")
#############################################################

##Q1. Variables and Data Types
product_name = "Gaming Mouse"  # str  -> text
print(product_name, type(product_name))

price = 24.99                   # float -> number with a decimal
print(price, type(price))

quantity = 40                   # int -> whole number
print(quantity, type(quantity))

is_available = True             # bool -> True or False
print(is_available, type(is_available))

total_value = price * quantity
# :.2f means "show exactly 2 numbers after the decimal point"
print(f"Total inventory value: ${total_value:.2f}")

#Q2 String operations
sentence = "python programming is fun and powerful"
#title() makes every word start with a capital letter
print(sentence.title())

#lower() turns everything small so "P" and "p" count the same
print(sentence.lower())

#replace(old, new) swaps one piece of text for another
print(sentence.replace("fun", "exciting"))

#"python " is 7 beads (0-6), so "programming" starts at 7.
#"programming" has 11 letters, so it ends before position 18
print(sentence[7:18])

#startswith / endswith give True or False
print(sentence.startswith("python"))
print(sentence.endswith("powerful"))

#Q3. Conditionals
# def print_grade(score):
#     if score >= 90:
#         print("Grade: A+ (Outstanding)")
#     elif score >= 80:
#         print("Grade: A (Excellent)")
#     elif score >= 70:
#         print("Grade: B (Good)")
#     elif score >= 60:
#         print("Grade: C (Average)")
#     elif score >= 50:
#         print("Grade: D (Below Average)")
#     else:
#         print("Grade: F (Fail)")

#     if score >= 50:
#         print("Pass")
#     else:
#         print("Fail")

# score = float(input("Enter percentage: "))
# for test_score in [score]:
#     print("Score:", test_score)
#     print_grade(test_score)

#Q4. Loops
#a) Write a for loop that prints the multiplication table of 7 (from 7×1 to 7×10) in the format: "7 x 3 = 21"
# print("Table of 7")
# for i in range(1, 11):
#     print(f"7 x {i} = {7 * i}")

#b) Using a while loop, find and print the sum of all numbers from 1 to 100 that are divisible by both 3 and 5

# number = 1
# total = 0
# while number <= 100:
#     if number % 3 == 0 and number % 5 == 0:
#         total = total + number
#     number = number + 1  
# print("Sum of numbers divisible by 3 and 5:", total)

#c) Write a nested loop that prints this pattern:
# for row in range(1, 6):
#     for star in range(row):
#         print("*", end="")   # end="" stops Python jumping to a new line
#     print()                  # now jump to the next line

#Q5. Basic Functions
def calculate_bmi(weight_kg, height_m):
    bmi = round(weight_kg / (height_m ** 2), 1)   # ** means "to the power of"
    if bmi < 18.5:
        category = "Underweight"
    elif bmi < 25:
        category = "Normal"
    elif bmi < 30:
        category = "Overweight"
    else:
        category = "Obese"
    return (bmi, category)   # a tuple = two things packed together

print(calculate_bmi(70, 1.75))
print(calculate_bmi(95, 1.68))

#b)A prime number can only be divided evenly by 1 and itself.
def is_prime(n):
    if n < 2:           # 0 and 1 are not prime
        return False
    for i in range(2, n):
        if n % i == 0:  # found a number that divides it evenly -> not prime
            return False
    return True

print("Primes between 1 and 50:")
primes = []
for n in range(1, 51):
    if is_prime(n):
        primes.append(n)
print(primes)

#Q6 Advanced Functions
#Write a function create_profile(**kwargs) that accepts any keyword arguments and returns a formatted string.
def create_profile(**kwargs):
    if "name" not in kwargs:
        kwargs["name"] = "Anonymous"
    lines = []
    for key, value in kwargs.items():
        lines.append(f"{key}: {value}")
    return "\n".join(lines)   # join glues the lines together with new-lines

print(create_profile(name="Alice", age=30, city="London", role="Developer"))

# Using lambda and sorted(), sort this list of tuples by the second element (score) in descending order:
students = [("Alice", 88), ("Bob", 95), ("Charlie", 72), ("Diana", 91)]
sorted_students = sorted(students, key=lambda x: x[1], reverse=True)
print(sorted_students)

#Write a function apply_operations(number, *operations) that takes a number and any number of functions as arguments, applies each function in sequence, and returns the final result.
def apply_operations(number, *operations):
    result = number
    for operation in operations:
        result = operation(result)
    return result

double = lambda x: x * 2
add_ten = lambda x: x + 10
square = lambda x: x ** 2
result = apply_operations(5, double, add_ten, square)
print(result) 

#Q7 Scope and Closures
def make_counter(start=0):
    count = start

    def increment():
        nonlocal count
        count = count + 1

    def get_count():
        return count

    return {"increment": increment, "get_count": get_count}


counter_a = make_counter()
counter_b = make_counter(10)
counter_a["increment"]()
counter_a["increment"]()
counter_b["increment"]()
print(counter_a["get_count"]())   
print(counter_b["get_count"]())  

#Q8  Lists and Tuples
#a) Given the list below, perform the following operations and print the result of each
numbers = [15, 8, 23, 4, 42, 16, 7, 35, 19, 11]

#sorted() makes a NEW sorted list; the original stays the same
descending = sorted(numbers, reverse=True)
print("Descending:", descending)
print("Original unchanged:", numbers)

ascending = sorted(numbers)
print("Second largest:", descending[1])
print("Second smallest:", ascending[1])

evens = [n for n in numbers if n % 2 == 0]
print("Even numbers:", evens)

even_or_odd = ["even" if n % 2 == 0 else "odd" for n in numbers]
print("Even/odd labels:", even_or_odd)

# Write a function analyse_scores(scores) that takes a list of tuples (name, score) and returns a dictionary with keys:
def analyse_scores(scores):
    highest = scores[0]   # start by guessing the first person is best AND worst
    lowest = scores[0]
    total = 0
    for name, score in scores:    # unpack each tuple into name and score
        if score > highest[1]:
            highest = (name, score)
        if score < lowest[1]:
            lowest = (name, score)
        total = total + score
    average = round(total / len(scores), 1)
    return {"highest": highest, "lowest": lowest, "average": average}

scores = [("Alice", 88), ("Bob", 72), ("Charlie", 95), ("Diana", 64), ("Eve", 81)]
print(analyse_scores(scores))

#Using tuple unpacking and a list comprehension, swap the first and last elements of each inner tuple and filter out any tuple where the sum of elements is less than 10:
#    "if a + b >= 10" keeps only the pairs whose sum is 10 or more.
pairs = [(3, 8), (1, 2), (7, 5), (4, 9), (2, 1)]
swapped = [(b, a) for (a, b) in pairs if a + b >= 10]
print(swapped)

#Q9  Dictionaries and Sets
#a) You have a list of orders. Write code to produce a summary dictionary that shows, for each product: total quantity sold, total revenue, and number of orders.

orders = [
    {"product": "Laptop", "qty": 2, "price": 999.99},
    {"product": "Mouse", "qty": 5, "price": 29.99},
    {"product": "Laptop", "qty": 1, "price": 999.99},
    {"product": "Keyboard", "qty": 3, "price": 79.99},
    {"product": "Mouse", "qty": 2, "price": 29.99},
    {"product": "Monitor", "qty": 1, "price": 449.99},
    {"product": "Keyboard", "qty": 1, "price": 79.99},
]

summary = {}
for order in orders:
    product = order["product"]
    if product not in summary:   # first time we see this product: make a blank card
        summary[product] = {"total_qty": 0, "total_revenue": 0, "num_orders": 0}
    summary[product]["total_qty"] += order["qty"]
    summary[product]["total_revenue"] += order["qty"] * order["price"]
    summary[product]["num_orders"] += 1

for product, info in summary.items():
    print(f"{product}: qty={info['total_qty']}, "
          f"revenue=${info['total_revenue']:.2f}, orders={info['num_orders']}")

 #b) Two teams submitted their project preferences.
team_a = {"API Design", "Database", "ML Model", "Dashboard", "Auth System"}
team_b = {"Dashboard", "Mobile App", "API Design", "Chatbot", "Auth System"}

print("\nBoth teams want (intersection):", team_a & team_b)
print("Only Team A (difference):", team_a - team_b)
print("Only Team B (difference):", team_b - team_a)
print("All projects (union):", team_a | team_b)
print("Wanted by exactly one team (symmetric difference):", team_a ^ team_b)

#Q10. Modules and Imports
#a) Using the math and random modules, write code that:

random_numbers = []
for i in range(10):
    random_numbers.append(random.uniform(1.0, 100.0))

for num in random_numbers:
    # ceil = round UP, floor = round DOWN
    print(f"{num:.2f} -> ceiling {math.ceil(num)}, floor {math.floor(num)}")

mean = sum(random_numbers) / len(random_numbers)
print("Mean:", round(mean, 2))

#b) Using the datetime module:
today = date.today()
# %d = day, %B = full month name, %Y = 4-digit year
print("Today:", today.strftime("%d %B %Y"))

new_year = date(2027, 1, 1)
days_left = (new_year - today).days    # subtracting dates gives a time gap
print("Days until New Year's Day 2027:", days_left)

# weekday(): Monday = 0. How many days until the next Monday?
days_until_monday = (0 - today.weekday()) % 7
if days_until_monday == 0:     # today IS Monday, so "next" Monday is 7 days away
    days_until_monday = 7
next_monday = today + timedelta(days=days_until_monday)

print("Next 5 Mondays:")
mondays = []
for i in range(5):
    mondays.append(next_monday + timedelta(weeks=i))
for monday in mondays:
    print(monday.strftime("%d/%m/%Y"))

#Q11. Error Handling
#Write a function safe_calculator(expression_str) that takes a string like "10 + 5" or "20 / 0" and:

def safe_calculator(expression_str):
    try:
        parts = expression_str.split()      # "10 + 5" -> ["10", "+", "5"]
        if len(parts) != 3:
            raise ValueError("wrong format")
        num1 = float(parts[0])              # float("abc") causes ValueError
        operator = parts[1]
        num2 = float(parts[2])

        operations = {
            "+": lambda a, b: a + b,
            "-": lambda a, b: a - b,
            "*": lambda a, b: a * b,
            "/": lambda a, b: a / b,
            "//": lambda a, b: a // b,
            "%": lambda a, b: a % b,
            "**": lambda a, b: a ** b,
        }
        # If the operator isn't in the dictionary, this raises KeyError
        result = operations[operator](num1, num2)
    except ValueError:
        print(f"Error: '{expression_str}' is not valid. Use: number operator number")
    except ZeroDivisionError:
        print("Error: You can't divide by zero!")
    except KeyError:
        print(f"Error: Operator '{parts[1]}' is not supported.")
    else:
        print(f"{expression_str} = {result}")
    finally:
        print("Calculation attempted.")


for expr in ["10 + 5", "20 / 0", "abc * 2", "8 ^ 3"]:
    safe_calculator(expr)

#Q12. File Handling

employees = [
    {"name": "Priyanka", "department": "Engineering", "salary": 75000},
    {"name": "Bob", "department": "Marketing", "salary": 52000},
    {"name": "Charlie", "department": "Engineering", "salary": 82000},
    {"name": "Diana", "department": "HR", "salary": 48000},
    {"name": "Eve", "department": "Marketing", "salary": 58000},
]

# a) Save to JSON ("w" = write)
try:
    with open("employees.json", "w") as json_file:
        json.dump(employees, json_file, indent=4)
    print("Saved employees.json")
except OSError as error:
    print("Could not write JSON file:", error)

#b) Reads the JSON file back, then writes a CSV file employees.csv with headers
try:
    with open("employees.json", "r") as json_file:
        loaded_employees = json.load(json_file)
except FileNotFoundError:
    print("employees.json was not found!")
    loaded_employees = []
except json.JSONDecodeError:
    print("employees.json is not valid JSON!")
    loaded_employees = []

try:
    with open("employees.csv", "w", newline="") as csv_file:
        writer = csv.DictWriter(csv_file, fieldnames=["name", "department", "salary"])
        writer.writeheader()                 # writes: name,department,salary
        writer.writerows(loaded_employees)   # writes one line per employee
    print("Saved employees.csv")
except OSError as error:
    print("Could not write CSV file:", error)

# c) Read the CSV and summarise
try:
    with open("employees.csv", "r") as csv_file:
        reader = csv.DictReader(csv_file)
        rows = list(reader)

    total_employees = len(rows)
    total_salary = 0
    dept_totals = {}
    for row in rows:
        salary = float(row["salary"])    # CSV stores everything as text, so convert
        total_salary += salary
        dept = row["department"]
        dept_totals[dept] = dept_totals.get(dept, 0) + salary

    average_salary = total_salary / total_employees
    top_department = max(dept_totals, key=dept_totals.get)   # biggest total wins

    print("Total employees:", total_employees)
    print(f"Average salary: ${average_salary:,.2f}")
    print(f"Department with highest total salary: {top_department}"
          f"(${dept_totals[top_department]:,.2f})")
except FileNotFoundError:
    print("employees.csv was not found!")
except (KeyError, ValueError) as error:
    print("The CSV file has a problem:", error)

