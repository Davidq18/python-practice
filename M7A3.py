# Name: David Quezada
# Student ID: 1021625
# Section: 32659
# Assignment: Module 7 Assignment 3
calender = ['', 'January', 'February', 'March', 'April', 'May', 'June', 'July', 'August', 'September', 'October', 'November', 'December',]
privilege = []
class Admin:

    def __init__(self, first_name, last_name, user_id, last_login, password):
        self.first_name = first_name
        self.last_name = last_name
        self.user_id = user_id
        self.last_login = last_login
        self.password = password


    def show_privileges(self):
        print(f"{self.first_name} {self.last_name} has the following privileges:")
        print(f"{privilege[0]}")
        print(f"{privilege[1]}")
        print(f"{privilege[2]}")
        print(f"{privilege[3]}")




    def add_privilege(self, strings):
        privilege.append(strings)









class User:

    def __init__(self, first_name, last_name, user_id, last_login, password):
        self.first_name = first_name
        self.last_name = last_name
        self.user_id = user_id
        self.last_login = last_login
        self.password = password

    def greet_user(self):
        print(f"Welcome to the jungle {self.first_name} {self.last_name}, you gonna die")

    def describe_user(self):
        print(f"Accessing user {self.user_id}:")
        print(f"{self.first_name} {self.last_name} last logged in on {self.last_login}")

    def new_login(self, month, day, year):
        self.month = month
        self.day = day
        self.year = year

        if 1 <= month <= 12 and 1 <= day <= 31 and year >= 0:
            self.last_login = f"{self.first_name} {self.last_name} last logged in on {calender[self.month]} {self.day}, {self.year}"
        elif month >= 13 or month <= 0:
            print("That is not a valid month")
        elif day >= 32 or day <= 1:
            print("That is not a valid day")
        elif year <= 0:
            print("That is not a valid year")


# hard-coded calls
jim = User(first_name='Jim',
           last_name='Bob',
           user_id=1000,
           last_login='June 12, 1998',
           password='password123')
jim.describe_user()
jim.greet_user()
joe = User('Joe',
           'Bob',
           1001,
           'July 4, 2001',
           'babygirl')
joe.greet_user()
joe.describe_user()
joe.new_login(2, 3, 2025)
joe.describe_user()
joe.new_login(15, 3, 2025)
joe.new_login(2, 35, 2025)
joe.new_login(2, 3, -55)

alice = Admin('Alice',
              'Wonder',
              1,
              'September 3, 2022',
              'P@ssw0rd')
alice.add_privilege('delete post')
alice.add_privilege('delete user')
alice.add_privilege('add user')
alice.add_privilege('give admin rights')
alice.show_privileges()