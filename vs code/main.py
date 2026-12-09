from operation import student_nameroll
from operation import student_details

while True :
    print("=======STUDENT MANAGE SYSTEM======")
    print("1 = add student ")
    print("2 = view student ")
    print("3 = exit ")
    n = int(input("enter requirment : "))
    if n == 1 :
        student_nameroll()
    elif n==2:
        student_details()
    elif n == 3 :
        break
    else :
        print("invalid .....")