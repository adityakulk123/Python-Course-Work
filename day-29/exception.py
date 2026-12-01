'''
try:
    z='x'+1
except TypeError:
    print("we can't add diff datatypes")
else:
    print("No error",z)
finally:
    print("End of the program")
    '''

'''
try:
   # a=12+10
    l=[2,3,3,12,21]
    print(l[10])
    a=10/0
    k={1:1,2:2,3:3}
    print(k[4])
    c=int(input("enter the num:"))
    z='x'+1
except TypeError:
    print("we cant add diff datatypes")
except KeyError:
    print("the key is not there")
except IndexError:
    print("Name is not defined")
except  NameError:
    print("give proper dta types")
else:
    print("no error")
finally:
    print("the program completd")
    '''
'''
try:
   # a=12+10
    l=[2,3,3,12,21]
    print(l[10])
    a=10/0
    k={1:1,2:2,3:3}
    print(k[4])
    c=int(input("enter the num:"))
    z='x'+1
except Exception as e:
    print("Error occured",e)

else:
    print("no error")
finally:
    print("the program completd")
    '''

try:
    a=int(input("enter the amount: "))
    if a<0:
        raise Exception("enter the proper amount")
except Exception as e:
    print("error occered",e)
else:
    print("No error")
finally:
    print("end of the program")