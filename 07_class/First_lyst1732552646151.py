#------------ Global and Local variable-------
#Example-1
"""
def f1():
    x=10 #local variable
    print(x)
f1()
"""
#Example-2
"""
x=20 #Global Variable
def f2():
    print(x) # accessing global variable x
f2()
"""
#Example-3
"""
x=20
def f1():
    x=10 #local variable
    print(x) # accessing local variable x
f1()
print(x) # accessing global variable x
"""

#Example-4
"""
x=20 
def f1():
    global x
    x=10 #global variable
    print(x) #global variable
f1()
print(x)
"""
#Example-5
x=20
def f1():
    global_variables=globals()
    x=10 #local variable
    print(x) #local variable
    global_variables['x']=25 #global Variable
    print(global_variables['x']) #global Variable
f1()
print(x)

#------------Operator Overloading -----------
"""
class Line:
    def __init__(self,l):
        self.length=l
    def show_length(self):
        print("Length=",self.length)
    def __add__(self,other):
        return Line(self.length+other.length)

l1=Line(10)
l2=Line(20)
l1.show_length()
l2.show_length()
l3=l1+l2 #l3= __add__(l1,l2)
l3.show_length()
"""
#--------------------Name Mangling ---------
"""
class Test:
    __x=5 # Invisible static Variable
    y=10  #static Visible variable
    def __init__(self,a):
        self.__a=a

t1=Test(6)
print(t1._Test__a)



for k,v in Test.__dict__.items():
    print(k,v)
print(Test._Test__x)
"""      