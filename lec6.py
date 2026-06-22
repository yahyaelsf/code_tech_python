# year = int(input("Enter Your year birthday :"))
# def calculateDays(year):
#     new_years = 2026 - year
#     num_days =  new_years * 365
#     return f"the total days for you is : {num_days}"

# result = calculateDays(year)
# print(result)

# def info():
#     global x 
#     x = 5
#     print("*" * 20)

# info()
# print(x)
# import datetime
# print(datetime.datetime(1998,6,1).strftime("%x"))
from termcolor import colored
from pyfiglet import figlet_format

ascii_art = figlet_format("Hacker")
print(colored(ascii_art , "yellow" , attrs=["concealed"]))
# import mood
# mood.wlcome()