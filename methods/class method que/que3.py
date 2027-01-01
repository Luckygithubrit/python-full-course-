class Product:
    tax_rate=18

    @classmethod
    def change_tax(cls,new_tax):
        old_tax=cls.tax_rate
        
        print(f"the old tax is {old_tax} and the new tax is {new_tax}")
obj=Product()
obj1=Product()
obj2=Product()
obj3=Product()

obj.change_tax("19")
obj1.change_tax("16")
obj2.change_tax("20")
obj3.change_tax("30")

# Student.change_company("lukcu")