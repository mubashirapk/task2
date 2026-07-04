# amount=int(input("enter the amount:"))
# if amount>5000:
#     discount=amount*20/100
#     print("discount",discount)
# elif amount>2000:
#     discount=amount*10/100
#     print("discount",discount)
# else:
#     discount=0
# final_amount=amount-discount 
# print("final payable amount",final_amount)


# num=3
# last_digit=num % 10
# if last_digit==0 :
#     print("not vaild")
# elif last_digit % 3==0:
#     print("vaild")
# else:
#     print("not vaild")  

# a=input("enter the string:") 
# b=input("enter the string:")
# if sorted(a)==sorted(b) :
#     print("anagram")
# else:
#     print("not anagram")


# a=input("enter the username:")
# b=input("enter the password:")  
# if a=="admin"and b=="secret":
#     print("login successful")  
# else:
#     print("invaild")        

# num=int(input("enter the number:"))
# if num%3==0 and num%5==0:
#     print("fizz buzz")
# elif num%5==0:
#     print("buzz")  
# elif num%3==0:
#     print("fizz") 
# else:
#     print("not divisible")

# num=int(input("entet a number:"))
# if num%3==0 and num%5==0:
#     print("divisible")
# else:
#     print("not divisible")    

# name=input("enter student name:") 
# age=int(input("enter age:"))
# percentage=float(input("enter exam percentage:"))  
# income=float(input("enter family annual income:"))
# other=input("other scholarship(yes/no):")
# if age>=17 and  age<=25 and income<80000 and other=="no":
#     if percentage >=85:
#         print("full scholarship")
#     elif percentage>=70:
#         print("partial scholarship")
#     else:
#         print("not eligible")
    


tenth = input("Passed 10th? (yes/no): ")

if tenth == "yes":
    twelfth = input("Passed 12th? (yes/no): ")

    if twelfth == "yes":
        percentage = float(input("Enter 12th Percentage: "))

        if percentage > 75:
            print("Eligible for Engineering Admission.")
        else:
            print("Eligible for General Degree.")
    else:
        print("Complete 12th to proceed.")
else:
    print("Not eligible for admission.")























