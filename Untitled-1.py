name = "Priyanka"

def greet(name):
    return f"Hello, {name}!"

print(greet("name"))

def calculator(operation, *numbers):
    if operation == "add":
        return sum(numbers)
    elif operation == "multiply":
        result = 1
        for num in numbers:
            result *= num
        return result
    elif operation == "avg":
        return sum(numbers) / len(numbers)
print(calculator("add", 1, 2, 3, 4, 5))
print(calculator("multiply", 1, 2, 3, 4, 5))


def build_profile(name, age, **details):
    profile = {
        "name": name,
        "age": age
    }
    profile.update(details)
    return profile
print(build_profile("Priyanka", 33, city="London", occupation="Data Engineer"))
print(build_profile("Priyanka", 33, city="London", company="ITC"))

#students = [
# {"name": "Charlie", "grade": 78},
#{"name": "Alice", "grade": 92},
#{"name": "Bob", "grade": 85},
#]
#by_grade = sorted(students, key=lambda x: x["grade"], reverse=True)

numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
evens = list(filter(lambda x: x % 2 == 0, numbers))
print (evens)

fruits = ["apple", "banana", "cherry", "date", "elderberry"]
print(fruits[1:3])
print(fruits[:2])
print(fruits[-2:])
print(fruits[::2])
print(fruits[::-1])

fruits.append("fig")
print(fruits)
fruits.insert(2, "grape")
print(fruits)
fruits.remove("banana")
print(fruits)
removed_last = fruits.pop()
print(removed_last, fruits)

squares = [x**2 for x in range(1, 11)]

print(squares)

words = ["hi", "hello", "hey", "greetings", "yo", "welcome"]
result = [word for word in words if len(word) > 4]
print(result)

coordinates = (10,20)
x,y = coordinates
print(f"x: {x}, y: {y}")


try:
    num = int(input("Enter a number: "))
    result = 100 / num
    print(f"100 / {num} = {result}")
except ZeroDivisionError:
    print("Error: Cannot divide by zero!")
except ValueError:
    print("Error: Please enter a valid number!")
else:
    print("Else")
finally:
    print("Execution completed.")

def validate_age(age):
    if not isinstance(age, int):
        raise TypeError("Age must be an integer")
    if age < 0 or age > 150:
        raise ValueError(f"Age {age} is not realistic (0-150)")
    return True

for test in [25, -5, 200, "thirty"]:
    try:
        validate_age(test)
    except (TypeError, ValueError) as e:
        print(f"{test} → Error: {e}")
    else:
        print(f"{test} is a valid age")


#File handling
with open("notes.txt", "w") as f:
    f.write("Python file handling\n")
    f.write("This is another line of the note\n")
    f.write("My name is Priyanka")
with open("notes.txt", "r") as f:
    content = f.read()
print(content)

with open("notes.txt", "a") as f:
    f.write("Always handle FileNotFoundError\n")
    

