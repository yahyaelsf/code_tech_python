# import math
# x =2
# y = 3
# a = 3.1
# print(math.floor(a))
# this code for >>>
# name = "yahya El Saftawi"
# print(name.split())
# print(name.replace("y" , "Z" , 2))
# # print(name[15])
fisrt_name = "yahya"
last_name = "elsaftawi"
full_name = fisrt_name + " "+ last_name
# print(full_name)
# jsjssjss
# name = "yahya" 
# age = 25
# print("my name is" + name + "and my age is " + str(age))
# print(f"mu name is {name} and age is {age}")
# name = "yahya El Saftawi" 
# print(name[5:])
# name = input("Enter your name :")
# print(f"your name is : {name}")
# yahya@gmail.com
# your username is yahya
# your company is : gmail
# your extention is : com

# yahya@gmail.com
email = input("Enter Your email :")
user_index = email.find("@")
user_name = email[:user_index]
company_index = email.find(".")
company = email[user_index + 1:company_index]
extention = email[company_index+1 :]
print(f"your user name is : {user_name}")
print(f"yourv extention is : {company}")
print(f"yor extention is {extention}")