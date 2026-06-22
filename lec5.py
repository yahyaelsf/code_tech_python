# user = {
#     "id" : 1,
#     "name" : "yahya",
#     "age" : 18,
# }
# user["is_single"] = True
# new_data = {"graduated" : True}
# user.update(new_data)
# user |= {"family_name" : "Elsaftawi"}
# user.pop("name")
# print(user)
# print(user.values())
# for data in user :
#     print(f"the key :{data} is {user[data]}")
# print(user.items())
# for x , y in user.items():
#     print(f"the key is {x} and value is {y}")
# names = ["yahya" , "ali", "mohammmed"]
# for x , y in enumerate(names):
#     print(f"{x} => {y}")
# name = "yahya"
# for x , y in enumerate(name):
#     print(f"{x} => {y}")
# for i in range(1,101) :
#     if i % 3 == 0 and i % 5 == 0:
#         print(f"number {i} is :FizzBuzz")
#     elif i % 3 == 0 : 
#         print(f"number {i} is :Fizz")
#     elif i % 5 == 0 : 
#         print(f"number {i} is :Buzz")
# /////////////// Function 
# def add(*args) :
#     result = 0
#     for i in args:
#         result += i # result = result + i
#     return result
# result = add()
# result1 = add( 20 , 50 , 20 , 54 )
# print(result)
# print(result1)
# def full_name(**data):
#     for key , value in data.items():
#         print(f"key is : {key} , value is : {value}")

# full_name(last_name ="elsaftawi" ,mid_name = "wael",first_name = "yahya")

# x = 5
# def xyz(y) :
#     global x 
#     print(x + y)
# print(x)
# xyz(10)
# def hello(name , age) :
#     return f"Hello {name} and age is {age}"
# test = lambda name , age : f"Hello {name} and age is {age}"
# x = hello("yahya", 26)
# print(x)
# print(test("ali" , 25))
# print(type(test))
def factorial(n):
    if n == 1:       # base case
        return 1
    return n * factorial(n - 1)
print(factorial(10))