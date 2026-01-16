# Name: David Quezada
# Student ID: 1021625
# Section: 32659
# Assignment: Module 8 Assignment 2

with open('input.txt') as file_object:
    data_list = file_object.readlines()

user_agents = []
sitemaps = []
crawl_delay = []

for line in data_list:
    if line.startswith("User-agent:"):
        user_agents.append(line.strip().split(":")[1].strip())
    elif line.startswith("Sitemap:"):
        sitemaps.append(line.strip().split(":")[2].strip())
    elif line.startswith("Crawl-delay:"):
        crawl_delay.append(line.strip().split(":")[1].strip())


with open('output.txt','w') as file_object:
    print("Here are the user agents:", file=file_object)
    for agent in user_agents:
        print(f"User-agent: {agent}", file=file_object)
    for sitemap in sitemaps:
        print(f"Sitemap: https:{sitemap}", file=file_object)
    print("Here are the crawl delays:", file=file_object)
    print(f"Crawl-Delay: {crawl_delay[0]}", file=file_object)



