from student import Student

student_list = []

def student_details():
    if len(student_list) == 0 :
        print("student list id empty ....")
    else :
        for i in student_list :
            i.get_data()

def student_nameroll():
    student_id = int(input("enter student id :"))
    name = input("enter student name :")
    age = int(input("enter student age:"))
    course =  input("course of the student :")
    marks = int(input("enter mark of the student :"))
    s1 = Student(student_id,name,age,course,marks)
    student_list.append(s1)
