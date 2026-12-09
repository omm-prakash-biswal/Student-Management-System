class Student:
    def __init__(self,id,name,age,course,marks):
        self.id = id
        self.name = name
        self.age = age
        self.course = course
        self.marks = marks

    def get_data(self):
        print(f"student id {self.id} \n name : {self.name} \n age : {self.age} \n course : {self.course} \n marks : {self.marks}")
