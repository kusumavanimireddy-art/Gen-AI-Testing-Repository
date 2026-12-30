#age=int(input("enter age:"))
#2
# 3
# print("student age is:",age)



#try:
    #a=int(input("enter num 1:"))
   # b=int(input("enter num 2:"))
    #c=a/b
   # print("Result is:",c)
#except:
#    print("something went wrong")
#finally:
 #   print("i will always do my job")#     


# try:
#     a=int(input("enter num 1:"))
#     b=int(input("enter num 2:"))
#     c=a/b
#     print("Result is:",c)
# except ValueError as e:
#     print("invalid answer",e)
# except ZeroDivisionError:
#     print("i will always do my job") 


try:
    a=int(input("enter num 1:"))
    b=int(input("enter num 2:"))
    c=a/b
except ValueError as e:
    print("something went wrong")
except ZeroDivisionError as e:
    print("i will always do my job")
else:
    print("Result is:",c)            