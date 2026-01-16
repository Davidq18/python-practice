# Name: David Quezada
# Student ID: 1021625
# Section: 32659
# Assignment: Module 4 Assignment 4
scout_badges = []
guy_dict1 = {'name': 'Jimmer',
              'age': 23,
              'scout rank': 'Eagle', }


print("I know Jimmer has three scout badges, what are they?")
badge1 = input("The first badge is: ")
badge2 = input("The second badge is: ")
badge3 = input("The third badge is: ")
scout_badges.append(badge1)
scout_badges.append(badge2)
scout_badges.append(badge3)
guy_dict1['scout badges'] = scout_badges
print(guy_dict1)


