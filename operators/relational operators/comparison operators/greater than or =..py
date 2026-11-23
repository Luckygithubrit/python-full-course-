

# # # SVD
  
print(10>=10)#True
print(10>=10.0)#TRue
print(10>=2)#True
print(True>=False)#True
print(2+3j>=4)#Typeerror
print((2+4j)>=(3+4j))#Typeerror


# #SVD-MVD

print(10>=[49])#Type error
print(10>='fj')#Type error
print(10>={2,34})#Type error

# # # MVD-MVD

print([3,4]>=(3,5))#typr error
print("wefewf">="wefewf")#True
print({"abc">="abcd"})#False
print([1,2,3]>=[0,2,3,4])#True
print({7,32,6}>={2,3,4})#False
print({1:11}>={2:22})#type error
print("hello">="Hello")#True
print((25,'Sky')>=(25,'sky'))#False

