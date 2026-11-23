print(10<=10)#True
print(10<=10.0)#True
print(10<=2)#False
print(True<False)#False
print(2+3j<4)#typeerror
print((2+4j)<(3+4j))#Typeerror


# #SVD-MVD

print(10<=[49])#Type error
print(10<='fj')#Type error
print(10<={2,34})#Type error

# # # MVD-MVD

print([3,4]<=(3,5))#typr error
print("wefewf"<="wefewf")#True
print({"abc"<="abcd"})#True
print([1,2,3]<=[0,2,3,4])#False
print({7,32,6}<={2,3,4})#False
print({1:11}<={2:22})#type error
print("hello"<="Hello")#False
print((25,'Sky')>=(25,'sky'))#True