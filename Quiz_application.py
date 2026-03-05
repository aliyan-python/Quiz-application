# Quiz Application.
# Objective:Create A quiz application in Python that asks multiple-choice questions,calculates the total score,and displays the final grade.

score = 0

print("Welcome To Python Quiz!\n:")

# Question 1
print("1. What is the output of print(2 + 3)?")
print("a) 23")
print("b) 5")
print("c) 6")
answer = input("Enter your answer (a/b/c): ")

if answer == "b":
    score += 1

# Question 2
print("\n2. What is the output of print(2 + 3 * 2)?")
print("a) 10")
print("b) 8")
print("c) 7")
answer = input("Enter your answer (a/b/c): ")

if answer == "a":
    score += 1

# Question 3
print("\n3. Which keyword is used to define a function in Python?")
print("a) func")
print("b) def")
print("c) function")
answer = input("Enter your answer (a/b/c): ")

if answer == "b":
    score += 1


# Question 4
print("\n4. Which of these is a floating-point number in Python?")
print("a) 10")
print("b) 4")
print("c) 3.14")
answer = input("Enter your answer (a/b/c):")

if answer == "c":
    score += 1

# Question 5
print("\n5. What symbol is used for comments in Python?")
print("a) #")
print("b) //")
print("c) /**/")
answer = input("Enter your answer (a/b/c):")

if answer == "a":
    score += 1

# Show Total Score
print("\nYour Total Score is:", score, "/5")

# Grading System
if score == 5:
    print("Grade: A+")
elif score >= 4:
    print("Grade: A")
elif score == 3:
    print("Grade: B")
elif score == 2:
    print("Grade: C")
else:
    print("Grade: Fail")
