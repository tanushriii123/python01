#---------------------------------------------------------------
#                       Numeric Types
#--------------------------------------------------------------

#int 
v1 = 10
print('Value of v1 : ',v1)
v1= 10+20
print('Addition of numbers : ',v1)
print( 'DataType of v1 is',type(v1))

#float
v2 = 3.9
print( 'Value of v2 : ', v2)
v2 = 8.5 - 4.9
print( 'Value of v2 : ',v2, 'and type of v2 is ',type(v2))

#complex
v3 = 5 + 4j
print(v3)
v3= 66 - 7j
print('value of v3 is ', v3)
print( type(v3))

#-------------------------------------------------------------------------
#                                Boolean
#-------------------------------------------------------------------------
v4 = True
print('Value of v4 is ',v4)
print('Type of v4 : ', type(v4))
v4 = False
print('One type of boolean is ', v4)
print('Type of data : ',v4, 'is ', type(v4))

#-------------------------------------------------------------------------
#                               Sequence Types
#-------------------------------------------------------------------------

#str
v5 = 'Hey Siri, Good Morning'
print(v5)
v5 = 'Data Analysis'
print( 'The datatype of ',v5,'is ',type(v5))

#list
v6 = [1,'music','coffie',7,9.0]
print(v6)
print('The datatype of v6 is',type(v6))
v6 = [0,'j',1,'o',2,'k',3,'e'] 
print(v6, 'data type of this :', type(v6))

#tuple
val7= (0,9,8,7,6,5)
print(type(val7))
print(val7, 'is a tuple')
val7 = ('Hii','Hello','Bye')
print( val7 , ' This is a Tuple too')

#range
val0 = range(7)
print(val0)
print('This needs a loop')

#-------------------------------------------------------------------------
#                               Set Type
#-------------------------------------------------------------------------

#set
colors = {'black','white','red','purple'}
print(colors)
print('Datatype of colors is', type(colors))
num = {101,102,109,309,374,494,748}
print(num)
print('Datatype of num is ',type(num))


#-------------------------------------------------------------------------
#                               Mapping Type
#-------------------------------------------------------------------------

#dict
Employee = {'id':111,'name':'Games','department':'Cashier','payment':70000}
print(Employee)
print(type(Employee))
Dept = {'dept_no': 9,'dept_name':'Lecturer','employee_no': 10}
print(Dept)
print('Type of Dept is ', type(Dept))