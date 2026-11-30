#Operator Overloading in Python
#Operator overloading means giving an existing operator (+, -, *, ==, etc.) a different behavior depending on the objects on which it operates.

class Number:

    def __init__(self,n):
        self.n = n
    def __add__(self,other):
        return self.n + other.n
    def __sub__(self,other):
        return self.n-other.n
    def __mul__(self,other):
        return self.n*other.n
    def __truediv__(self,other):
        return self.n/other.n
    def __lt__(self,other):
        return self.n>other.n
    def __gt__(self,other):
        return self.n<other.n
    def __eq__(self,other):
        return self.n==other.n
    def __ne__(self,other):
        return self.n!=other.n

n1=Number(10)
n2=Number(20)


print(n1+n2)
print(n1-n2)
print(n1/n2)
print(n1>n2)
print(n1<n2)
print(n1==n2)
print(n1!=n2)
print(n1,n2)
