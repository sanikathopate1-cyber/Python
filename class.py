# class xyz:
#     def __init__(self,a,b):
#         self.num1=a
#         self.num2=b
#         print(self.num1)
#         print(self.num2)
#     def addition(self):
#         print(self.num1+self.num2)
#     def subtraction(self,a1,b1):
#         print(self.num1)
#         print(self.num2)
#         print(a1)
#         print(b1)
# x=xyz(5,4)
# x.addition()
# x.subtraction(9,8)

# class AreaOfShape:
#     def sqrs(self,s):
#         """this function shows the area of sqrs"""
#         print("area of square",s*s)
#     def rect(self,l,w):
#         """this function will returns u the area of rect"""
#         print("area of rectangle",l*w)
#     def triag(self,b,h):
#         """this function will returns u the area of triangle"""
#         print("area of triangle",b*h)
#     def circle(self,r):
#         print("area of circle",2*3.14*r)
#     def trapezium(self,x,y,h):
#         print("area of trapezium",(x+y)*h/2)
#     def rhombus(self,l,h):
#         print("Area of rhombus",(l*h)/2)
#     def kite(self,l,h):
#         print("Area of kite",(l*h)/2)
# o=AreaOfShape()
# o.sqrs(5)
# o.rect(5,4)
# o.triag(6,7)
# o.circle(2)
# o.trapezium(2,4,3)
# o.rhombus(2,5)
# o.kite(3,4)

# class Perimeter:
#     def rect(self,a,b):
#         print("Perimeter of rectangle",2*(a+b))
#     def sqrs(self,a):
#         print("Perimeter of square",4*a)
#     def triang(self,a,b,c):
#         print("Perimeter of triangle",a+b+c)
#     def parallelogram(self,a,b):
#         print("Perimeter of Parellogram",2*a+b)
#     def rhombus(self,a):
#         print("Perimeter of rhombus",4*a)
#     def trapezium(self,a,b,c,d):
#         print("Perimeter of trapezium",a+b+c+d)
#     def circle(self,r):
#         print("Perimeter of Cicle",2*3.14,r)
# o=Perimeter()
# o.rect(2,3)
# o.sqrs(3)
# o.triang(2,3,4)
# o.parallelogram(2,3)
# o.rhombus(3)
# o.trapezium(2,4,6,7)
# o.circle(2)

# class stringmethod:
#     def __init__(self,s):
#         self.s=s
#     def caseconvert(self):
#         print("upper case: ",self.s,"=",self.s.upper())  
#         print("lower case :",self.s,"=",self.s.lower())
#     def replacement(self,o,n):
#         print("replace: ",self.s,"=",self.s.replace(o,n))
#     def capitalize(self):
#         print("capetilize:",self.s,"=",self.s.capitalize())
#         print("title :",self.s,"=",self.s.title())
#     def strip(self):
#         print("strip :",self.s,"=",self.s.strip())
#     def findcharacter(self):
#         print("find character",self.s,"=",self.s.find("a"))
#     def countcharacter(self):
#         print("count the character :",self.s.count("l"))
#     def check_alpha(self):
#         print("check the string is alpha:",self.s.isalpha())   
#     def check_digit(self):
#         print("check the digit:",self.s.isdigit())
#     def check_alnum(self):
#         print("chck the string is alphanumeric:",self.s.isalnum())


# o=stringmethod("hello welcome to all")
# o.caseconvert()
# o.replacement("hello","hiii")
# o.capitalize()
# o.strip()
# o.findcharacter()
# o.countcharacter()
# o.check_alpha()
# o.check_digit()
# o.check_alnum()

# class listmethods:
#     def __init__(self):
#         self.l=[10,20,30]
#     def append(self):
#         self.l.append(40)
#         print("append :", self.l)
#     def extend(self):
#         self.l.extend([50,60])
#         print("extend",self.l)
#     def insert(self):
#         self.l.insert(1,15)
#         print("insert:",self.l)
#     def remove(self):
#         self.l.remove(10)
#         print("remove :",self.l)
#     def pop(self):
#         self.l.pop(2)
#         print("pop :",self.l)
#     def clear(self):
#         self.l.clear()
#         print("remove :",self.l)
#     def reverse(self):
#         self.l.reverse()
#         print("reverse : ",self.l)
#     def count_item(self):
#         print("count of 30:", self.l.count(30))
#     def index_item(self):
#         print("index of 30 :",self.l.index(30))
# o=listmethods()
# o.append()
# o.extend()
# o.insert()
# o.remove()
# o.pop()
# o.clear()
# o.reverse()
# o.count_item()
# o.index_item()

# class Student:
#     def __init__(self,name,marks1,marks2,marks3):
#         self.name=name
#         self.english=marks1
#         self.maths=marks2
#         self.science=marks3
#     def total(self):
#         print("name",self.name)
#         print("maths",self.maths)
#         print("Science",self.science)
#         print("engligh",self.english)
#         self.totals=self.maths+self.science+self.english
#         print("Total marks",self.totals)
#     def avg(self):
#         print("Total Avg :",self.totals/3)
#     def grade(self):
#         self.avgs=self.totals/3
#         if self.avgs>=75:
#             print("A")
#         elif self.avgs>=50:
#             print("B")
#         else:
#             print("C")    
        
# o=Student("xyz",89,85,65)
# o.total()
# o.avg()
# o.grade()

# class rectangle:
#     def __init__(self,length,width):
#         self.l=length
#         self.w=width
#     def areaofrec(self):
#         print("Area of rectangle",self.l*self.w)
#     def parimeter(self):
#         print("Perimeter of rectangle:",2*(self.l+self.w))
#     def sqrs(self):
#         if self.l==self.w:
#             print("Square")
#         else:
#             print("Rectangle")
# o=rectangle(2,5)
# o.areaofrec()
# o.parimeter()
# o.sqrs()

# class Product:
#     def __init__(self,product_name,price,quantity):
#         self.product_name=product_name
#         self.price=price
#         self.quantity=quantity
#     def total_price(self,price,quantity):
#         print("Total Price",self.price*self.quantity)
#     def discount(self):
#        self.total_price=self.price*self.quantity
#        if self.total_price>5000:
#            print("10% discount",self.total_price*0.1)
#        else:
#            print("No discount")
#     def final_amount(self):
#         print("Final amount :",(self.total_price)-(self.discount))
# o=Product("Sanika",6000,2300)
# o.total_price(6000,2300)
# o.discount()
# o.final_amount()
# pin=int(input("Enter a pincode"))
# balance=int(input("Enter a balance"))
# class ATM:
#     def __init__(self,pin,balance):
#         self.pin=pin
#         self.balance=balance
#     def check_pin(self):
#         self.pincode=1154
#         if self.pin==self.pincode:
#             print("Correct pin")
#         else:
#             print("Incorrect pin")
#     def deposite(self,d):
#         self.balance+=d
#         print("New amt is added",self.balance)
#     def withdraw(self,a):
#         self.balance-=a
#         print("New amt is withdraw",self.balance)
#     def changepin(self,c):
#         self.pin==c
#         print("New pin",c)
# o=ATM(1154,5000)
# o.check_pin()
# o.deposite(12000)
# o.withdraw(5000)
# o.changepin(5588)
# class employeesal:
#     def __init__(self,name,sal_per_day,working_days):
#         self.name=name
#         self.sal_per_day=sal_per_day
#         self.working_days=working_days
#     def gross_salary(self):
#         print("Total Salary",self.sal_per_day*self.working_days)
#     def bonus(self):
#         self.total=self.sal_per_day*self.working_days
#         if self.total>30000:
#             print("Total bonus",self.total*1.5)
#         else:
#             print("No bonus")
#     def final_sal(self):
#         print("Final Salary",self.sal_per_day*self.working_days)
# o=employeesal("xyz",25000,6)
# o.gross_salary()
# o.bonus()
# o.final_sal()

#polymorphism:same function perform differently accordng to the object
# class cat:
#     def __init__(self,a,b):
#         self.name=a
#         self.sounds=b
#     def sound(self):
#         print(self.name)
#         print(self.sounds)
# c=cat("Tom","Meaw")

# class dog:
#     def __init__(self,a,b):
#         self.name=a
#         self.sounds=b
#     def sound(self):
#         print(self.name)
#         print(self.sounds)
# d=dog("pluto","bark")

# def funx(one):
#     return one.sound()
# funx(d)
# print("***********")
# funx(c)

# class rectangle:
#     def __init__(self,lenght,width):
#         self.l=lenght
#         self.w=width
#     def Area(self):
#         print("Area of rectangle",self.l*self.w)
#     def Perimeter(self):
#         print("Area of perimeter",2*(self.l+self.w))
# r=rectangle(2,3)
# r.AreaofRec(2,3)
# r.Perimeter(2,3)

    
# class trianngle:
#     def __init__(self,breagth,height,a,b,c):
#         self.br=breagth
#         self.h=height
#         self.a=a
#         self.b=b
#         self.c=c
#     def Area(self):
#         print("Area of triangle",1/2*self.br*self.h)
#     def Perimeter(self):
#         print("Perimeter of triangle",self.a+self.b+self.c)     
# o=trianngle(2,2,1,2,3)
# # o.Perimeter(2,3,5)

# def funx(one):
#     return one.Area(),one.Perimeter()
# funx(r)
# print("**********************")
# funx(o)

# *********inheritance*********
#base class/parent class
# class person:
#     def __init__(self,name,age):
#         self.name=name
#         self.age=age
#     def info(self):
#         print(self.name)
#         print(self.age)
#p=person("abc",45)

#derive/child class
# class employee(person):
#     def __init__(self,empid, name, age,dept):
#         self.empid=empid
#         self.dept=dept
#         person.__init__(self,name,age)
#     def info(self):
#         print(self.empid)
#         print(self.dept)
#         person.info(self)
#         #print(self.name)
#         #print(self.age)
# e=employee(101,"abc",25,"it")
# e.info()

# class employee:
#     def __init__(self,empid,empname):
#         self.empid=empid
#         self.empname=empname
#     def display(self):
#         print(self.empid)
#         print(self.empname)
# o=employee()    

# class dept:
#     def __init__(self,dname,manid,deptid):
#         self.dname=dname
#         self.manid=manid
#         self.deptid=deptid
#     def display(self):
#         print(self.dname)
#         print(self.manid)
#         print(self.deptid)
# # o=dept
        
# class empall(employee,dept):
#     def __init__(self,empid,empname,depname,manid,deptid):
#         employee.__init__(self,empid,empname)
#         dept.__init__(self,depname,manid,deptid)
#     def display(self):
#         employee.display(self)
#         dept.display(self)
# e=empall(101,"sanika","IT",1001,201)
# e.display()

# class student:
#     def __init__(self,studid,stuname,age):
#         self.studid=studid
#         self.stuname=stuname 
#         self.age=age
#     def display(self):
#         print(self.studid)
#         print(self.stuname)
#         print(self.age)
# o=student    

# class course(student):
#     def __init__(self,coid,coname,studid,stuname,age):
#         self.coid=coid
#         self.coname=coname
#         student.__init__(self,studid,stuname,age)
#     def display(self):
#         print(self.coid)
#         print(self.coname)
#         student.display(self)
# # c=course()
# class enroll(course):
#     def __init__(self,fees, studid, stuname, age,coid,coname):
#         self.fess=fees
#         course.__init__(self,coid,coname,studid,stuname,age)
#     def display(self):
#         print(self.fess)
#         course.display(self)
# e=enroll(30000,101,"Sanika",25,101,"data analysis")
# e.display()

# class vehicle:
#     def __init__(self,brand,speed):
#         self.brand=brand
#         self.speed=speed
#     def start(self):
#         print("Car start")
#     def stop(self):
#         print("Car stop")
# v=vehicle()
# class car(vehicle):
#     def __init__(self,fuel_type,mileage,brand,speed):
#         self.fuel_type=fuel_type
#         self.mileage=mileage
#         vehicle.__init__(self,brand,speed)
#     def calculate(self,fuel_quantity):
#         print("Calculate range",self.mileage*fuel_quantity)
#         print(self.fuel_type)
#         print(self.mileage)   
#         vehicle.start(self)
#         vehicle.stop(self)
# c=car()
# c.calculate()

# class ElectricCar(vehicle):
#     def __init__(self,brand,speed,battery_capacity,charging_time):
#         self.battery_capacity=battery_capacity
#         self.charging_time=charging_time
#         vehicle.__init__(self,brand,speed)
#     def calculate(self,charging_cost):
#         print("Calculate charging cost",self.battery_capacity*charging_cost)
# e=ElectricCar("abc",200,50,12)
# e.calculate(2500)

#encapsulation****************
# class new:
#     def __init__(self,a,b,c):
#         #public variable
#         self.a=a
#         #protected variable
#         self._b=b
#         #private variable
#         self.__c=c
#     def display(self):
#         print("a",self.a)
#         print("b",self._b)
#         print("c",self.__C)
# o=new(7,7,7)
# # print(o.a)
# # print(o._b)
# # print(o.__c)
# o.a=10
# print(o.a)
# o._b=20
# # o.__c=20
# o.display()

# class bank:
#     def __init__(self,name,actno,balance):
#         self.name=name
#         self.actno=actno
#         self.__balance=balance
#     def info(self):
#         print("name",self.name)
#         print("actno:",self.actno)
#         print("balance:",self.__balance)
#     def  withdraw(self,wamt):
#         if self.__balance >wamt:
#                 self.__balance -=wamt
#                 print("withdraw amt:",self.__balance)
#         else:
#              print("Not Possible")
#     def credit(self,camt):
#         self.__balance+=camt
#         print("credit amt:",self.__balance)
# b=bank("sanika",10101,50000)
# b.info()
#x=int(input("enter amount"))
#b.withdraw(x)
# b.withdraw(10000)
# b.credit(1000)
# while True:
#     user=int(input("enter your method(c,w,exit)"))
#     if user=="c":
#           x=int(input("enter amount"))
#           b.credit(x)
#     elif user=="w":
#          y=int(input("enter  amount"))
#          b.withdraw(y)
#     else:
#           break

# class online_exam:
#     def __int__(self,exam_pass,maths,science,english):
#         self.exam_pass=exam_pass
#         self.maths=maths
#         self.science=science
#         self.english=english
#     def exam(self,password):
#         self.score=self.maths+self.science+self.english 
#         print("Total marks",self.score)
#         print("Total Avg",self.score/3)
#     def result(self,password):
#         if self.score>90:
#             print("A")
#         elif self.score>75:
#             print("B")
#         elif self.score>=50:
#             print("C")
#         else:
#             print("Failed")

#module and  packages
# a module is a single file containing Python code , whilw a package is a directory that organize related modules into a hierarchical structure.
#module is essentially any Python files saved with a .py extension.It can then be used in other Python programs using the import statement

#Packages
#A packges is a way to oraganize related modules into a directory hierrchy ,  mych like folders on a file system

# from new import addition
# print(addition(10,20))

# from new import hello
# print(hello)

# from abc import ABC,abstractmethod
# class vehical(ABC):
#     @abstractmethod
#     def start(self,a):
#         print(a," is started")
# # v=vehical()
# # v.start("Thar")

# class BMW(vehical):
#     def start(self, b):
#         print(b,"is started")
#     def stop(self,c):
#         print(c,"is stopped")
# B=BMW()
# B.start("Thar")
# B.stop("Thar ")

#overloding 
# class xyz:
#     def multi(self,a=1,b=1,c=1):
#         print(a*b*c)
# x=xyz()
# x.multi(10)
# x.multi(10,20)
# x.multi(10,20,30)

# class abc:
#     def add(self,a=0,b=0,c=0):
#         print(a+b+c)
# x=abc()
# x.add(10)
# x.add(10,20)
# x.add(10,20,30)

#file handling
# f=open("abc.txt","x")
# f=open("abc.txt","w")
# f.write("Good morning eveyone")
# f.close()

# f=open("abc.txt","r")
# print(f.read())  
# print(f.readline())
# print(f.readline())
# print(f.readlines())
# print(f.tell())
# f.seek(0)
# print(f.tell())

# f=open("xyz.doc","x")
# f=open("xyz.doc","w")
# f.write("I am learning python language")
# f.close()
# f=open("xyz.doc","r")
# print(f.read())
# f=open("ppt.ppt","x")

# f=open("ppt.ppt","w")
# f.write("I am learning data analysis")
# f.close()

# import os
# os.remove("abc.txt")

#Exception handling
try:
    l=[9,4]
    print(l[0])
except ZeroDivisionError as e:
    print(e)
except Exception as e:
    print(e)
except FileExistsError as e:
    print(e)
else:
    print("done")
finally:
    print("ok")

