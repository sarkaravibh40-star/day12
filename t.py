# variable scope
# there are three scope:-
# local
# global 
# non-local

# if True:
#     x=10
#     print(x)
# print(x)

# x=20
# def demo():
#     print(x)
#     x=10
#     return x


# print (f' this is output local {demo()}')
# print(f'this is output gobal {x}')

# local:- can be access in own place 
# global:-can be access from any place

# can we use local variable as global--yes
def add():
    global x 
    x=10
    print(x)
add()
print(x)

#can we use global variable as local--yes
x=10
def add():
    x=50
    print(x)
    print ( globals()['x'])
add()