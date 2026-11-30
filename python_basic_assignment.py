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
temp = float(input("Enter temperature: "))
unit = input("Enter unit (C for Celsius, F for Fahrenheit): ").upper()
if unit == "C":
    result = (temp * 9/5) + 32
    print(f"Temperature in Fahrenheit: {result}°F")
elif unit == "F":
    celsius = (temp - 32) * 5/9
    print(f"Temperature in Celsius: {celsius}°C")
else:
    print("Invalid unit. Please enter C or F")
    