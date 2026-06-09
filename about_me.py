# This prints a personal introduction of myself, Lena Hersloff. It includes my name, age, city, past career, reason for learning to code, a fun fact about me, and my favorite programming language so far. I also use f-strings to create more dynamic and readable output. This is a simple program to practice using variables, strings, and print statements in Python.

print("=" * 40)  # Prints a line of 40 equal signs
print("About Me")
print("=" * 40)

# Personal details stored as variables
first_name = "Lena"
last_name = "Hersloff"
age = 27
city = "Atlanta"
past_career = "Pharamacy Technician"
reason_for_learning = "I want to transition into a career in technology and I think learning to code is a great first step!"
fun_fact = "I can play the guitar and flute! I played more from elementary to high school, but I still enjoy playing these instruments for fun."
favorite_language = "Python"  #Because we're learning it right now and I heard its a great language for beginners!


# Display the introduction
print("Name:", first_name, last_name)
print("Age:", age)
print("City:", city)
print("Past Career:", past_career)
print("Reason for Learning:", reason_for_learning)
print("Fun Fact:", fun_fact)
print("Favorite Language:", favorite_language)

# f-strings let you embed variables directly in text
print(f"{first_name} {last_name} is {age} years old and lives in {city}.")
print(f"They are currently learning {favorite_language}.") 