class Student:
    school="ABC"

    @classmethod
    def change_school(cls,new_school):
        old_school=cls.school
        
        print(f"old school is {old_school} and the new school is {new_school}")
obj=Student()
obj1=Student()
obj2=Student()
obj3=Student()
obj.change_school("abhyas")
obj1.change_school("abhyas1")
obj2.change_school("abhyas3")
obj3.change_school("abhyas4")
# Student.change_company("lukcu")