class Student:
    company="ABC technologies"

    @classmethod
    def change_company(cls,new_cmp):
        old_cmp=cls.company
        
        print(f"the old company is {old_cmp} and the new compaany is {new_cmp}:")
obj=Student()
obj.change_company("lucky")
# Student.change_company("lukcu")