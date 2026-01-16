# Name: David Quezada
# Student ID: 1021625
# Section: 32659
# Assignment: Module 3 Assignment 6

name = input("What is the student name? ")
stu_score = int(input("What is their score? "))
if stu_score >= 90:
    print(f"{name} earned an A")
elif stu_score <= 89 and stu_score >= 80:
    print(f"{name} earned a B")
elif stu_score <= 79 and stu_score >= 70:
    print(f"{name} earned a C")
elif stu_score <= 69 and stu_score >= 60:
    print(f"{name} earned a D")
elif stu_score <= 59:
    print(f"{name} earned an F")