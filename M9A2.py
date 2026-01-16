# Name: David Quezada
# Student ID: 1021625
# Section: 32659
# Assignment: Module 9 Assignment 2

starting_string = """Print this in uppercase
Print this in lowercase
Print this as a title
Print this left justified (80 characters, with ='s)
Print this right justified (80 characters, with +'s)"""

lines_of_text =[]
lines_of_text = starting_string.split('\n')
print(lines_of_text)
A = starting_string[0:23].upper()

B = starting_string[24:47].lower()


C = starting_string[48:69].title()

D = starting_string[70:121].ljust(80, '=')

E = starting_string[122:175].rjust(80, '+')

S = ';'.join(lines_of_text)

F = starting_string.find('j', starting_string.find('j') + 5)
J = starting_string[F:F + 5]

print(f"{A}\n {B}\n {C}\n {D}\n {E}")
print(S)
print(J)












