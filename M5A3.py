# Name: David Quezada
# Student ID: 1021625
# Section: 32659
# Assignment: Module 5 Assignment 3

triviabank_dict = {}

print("Welcome to the trivia builder 3000")

while True:
    question_str = input("Enter the next question: ")
    if question_str == '':
        print("You did not enter a question, let's try again.")
        continue
    if question_str == 'Done':
        print("We will stop entering questions now")
        break
    answer_str = input("Enter the correct answer for that question: ")
    triviabank_dict[question_str] = answer_str
    if 'Done' in triviabank_dict:
        triviabank_dict.pop('Done')

print("Here is the final trivia dictionary:")
for A, key in triviabank_dict.items():
    print(f"The question is: {A}")
    print(f"And the answer is: {key}")