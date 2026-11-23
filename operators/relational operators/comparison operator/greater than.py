# # this operator is uses when thw first operator is  greater than second operand then it return true else false

# # # SVD
  
print(10>10)#False
print(10>10.0)#False
print(10>2)#True
print(True>False)#True
print(2+3j>4)#Typeerror
print((2+4j)>(3+4j))#Typeerror


# #SVD-MVD

print(10>[49])#Type error
print(10>'fj')#Type error
print(10>{2,34})#Type error

# # # MVD-MVD

print([3,4]>(3,5))#typr error
print("wefewf">"wefewf")#False
print({"abc">"abcd"})#False
print([1,2,3]>[0,2,3,4])#True
print({7,32,6}>{2,3,4})#False
print({1:11}>{2:22})#type error
print("hello">"Hello")#True

