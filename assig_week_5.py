#--------------------------------------------------------------------------------
#   Author   : Abdalrahman Ali Eltaher 
#   Date     : 04-09-2025
#   Subject  : Week 5 - Python (Elzero Course)
#--------------------------------------------------------------------------------

#----------------------- Assignments For Lessons 33 To 37 -----------------------

# [1]
print(bool(100))
print(bool(100.55))
print(bool([1,2,3,4]))
print(bool({1,2,3,4}))
print(bool())
print(bool(0))
print(bool([]))
print(bool({}))
print("="*50)

# [2] 
html = 80
css = 60
javascript = 70
print(html > 50 and css >50 and javascript >50)
print("="*50)

# [3]
num_one = 10
num_two = 20
num = 20
print(num > (num_one or num_two))
print(num > (num_one and num_two))
print("="*50)

# [4]
num_one = 10
num_two = 20
result = num_one + num_two
print(f"result = {result}")
result_expon = result**3
print(f"result after exponent 3 = {result_expon}")
result_div = result_expon % 26000
print(f"result after div = {result_div}")
result_div5 = result_div /5
print(f"result after div 5 = {result_div5}")
print(type(str(result_div5)))
print("="*50)

#----------------------- Assignments For Lessons 38 To 40 -----------------------

# [1]
# name = input("Insert Your Name: ")
# name = name.strip().capitalize()
# print(f"Hello {name}, Happy To See You Here.")

# [2]
# age = int(input("Enter Your Age: "))
# messages = (
#     "Hello Your Age Is Under 16, Some Articles Is Not Suitable For You",
#     f"Hello Your Age Is {age}, All Articles Is Suitable For You"
# )
# print(messages[age >= 16])

# # [3]
# first_name  = input("enter first name : ")
# second_name = input("enter second name : ")
# first_name = first_name.strip().capitalize()
# second_name = second_name.strip().capitalize()
# print(f"Hello {first_name} {second_name:.1}." )

# [4]
email = input("Enter Your email : ")
email = email.strip().lower()
username = email[:email.index("@")]
username = username.capitalize()
service_Provider = email[email.index("@")+1:email.index(".")]
domain = email[email.index(".")+1:]
print(f"Your Name Is: {username}")
print(f"Email Service Provider Is {service_Provider}")
print(f"Top Level Domain Is {domain}")


