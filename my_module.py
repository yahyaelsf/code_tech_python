def chuck_pass(password):
    check_length = len(password) >= 8
    # nums = ["0","1","2","3","4","5","6","7","8","9"]
    # is_nums = False
    # for i in password:
    #     for j in nums :
    #         if i == j : 
    #             is_nums = True
    check_nums = any(char.isdigit() for char in password)
    check_captil = any(char.isupper() for char in password)
    chars = "!@#$%^&*"
    check_char = any(char in chars  for char in password)
    total_condtion = sum([check_length ,check_nums , check_captil , check_char ])
    if total_condtion == 4 :
        print("password is very strong")
    elif total_condtion == 3 : 
        print("password is strong")
    elif total_condtion == 2:
        print("password is midd in strongth")
    else : 
        print("password is week") 