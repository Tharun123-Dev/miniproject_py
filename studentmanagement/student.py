#student details store
#2.student get details 
class Student:
    def __init__(self):
        self.roll_no=input("\n Enterthe student Roll Number: ")
        self.name=input("\t Enter the Name: ")
        self.ph_no=input("\t enter the phno: ")
        self.adress=input("\t enter the Student Adress : ")
        student_class=input("\t Enter the student class[ex: 1 2 3 4 5 6 7 8 9 10]: ")

        if student_class in StudentClass.classes:
            StudentClass.classes[student_class].studentList.append(self)
        else:
            new_class=StudentClass(student_class)
            new_class.studentList.append(self)
            StudentClass.classes[student_class]=new_class
        self.student_class=StudentClass.classes[student_class]
class StudentClass:

    classes={}
    def __init__(self,name):
        self.name=name
        StudentClass.classes[name]=self
        self.studentList=[]


def main():
    print("---welcome to nani's school---")
    print("\t1 To Get Student Details")  #t means tab it for space
    print("\t2 To Add New Student") 
    print("\t3 To Remove Student") 
    print("\t4 To Update Student Details") 
    print("\t5 To Get School Name") 
    print("\t6 To Get All Student Details") 
    print("\t7 To Get any Class Student Details") 

    option=input("enter any above given Option: ")
    print()
    if option=="1":
        pass
    elif option=="2":
        pass
    elif option=="3":
        pass
    elif option=="4":
        pass
    elif option=="5":
        pass 
    elif option=="6":
        pass 
    elif option=="7":
        pass  
    elif option=="8":
        pass     