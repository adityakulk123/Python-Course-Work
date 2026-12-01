'''
file = open("sample.txt ", "r")

print(file.read())
file.seek(0)
print(file.readline())
file.seek(0)
print(file.readlines())

file.close()
'''
'''
with open("sample.txt",'a')as  file:
    print(file.read())
    file.seek(0)
    print(file.readline())
    file.seek(0)
    print(file.readlines())
'''

#with open("sample.txt",'w') as file:
 #  file.write("pfs-70")

with open("sample.txt",'w+') as file:
    file.write("pfs-70")
    file.seek(0)
    print(file.read())
    