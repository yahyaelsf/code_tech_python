# num = 5
# num1 = str(num)
# print(num1)
# print(type(num1))
# names = ("yahya" , "ahi" , "mohammed")
# names1 = list(names)
# print(names1)
# print(type(names1))
# if condition :
# if(condition){
# login
# }
# wight = 62
# hieght = 170
# age = 25
# if wight > 60 and hieght >= 170 :
#     print("You can register in competition 1")
# elif age <= 25 :
#     print("You can register in competition 2")
# else :
#     print("You can not register in competition")
# admins = ["yahya" , "mohammed" , "ahmed"]
# pin = 1234
# name = input("Enter Your admin name :")
# if name in admins:
#     password = int(input("Enter Youe Password :"))
#     if password == pin :
#         print("Login Successfully")
#     else:
#         print("Error Password is wrong")
# else : 
#     print("Error : Failed To login")
# admins = ["yahya" , "mohammed" , "ahmed"]
# name = input("Enter username :")
# if name in admins :
#     print("choose 1 if you want to edit value")
#     print("choose 2 if you want to delete value")
#     choise = int(input("Enter your chooise :"))
#     if choise == 1 :
#         new_name = input("Enter new value :")
#         index_name = int(admins.index(name))
#         admins[index_name] = new_name
#         print(admins)
#         print("Edit value successfully : ")
#     if choise == 2 :
#         admins.remove(name)
#         print(admins)
#         print(f"user {name} is Deleted Successfully")
#     else : 
#         print("Your chooise is Wrong")
# else : 
#     print("User not exist !")
# count = 0 # start point
# while count <= 10 : #condition
#     if count == 5:
#         continue
#     print(f"{count}")
#     count = count + 1 # counter
#     # count += 1
# admins = ["yahya" , "mohammed" , "ahmed"]
# for i in admins:
#     print(f"name: {i}")
# count = 0 
# while count < len(admins) :
#     print(f"name: {admins[count]}")
#     count +=1
for i in range(1, 4):
    for j in range(1, 4):
        print(f"{i} x {j} = {i*j}")