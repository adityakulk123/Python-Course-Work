'''
import re

pattern = r'[a-z]'
text = '7codegnan'

res = re.match(pattern,text)

print("Pattern Found" if res else "Pattern Not Found")
'''
'''
import re

pattern = r'[a-z]'
text = 'codegnan'

res = re.match(pattern,text)

print(res.group() if res else "Pattern Not Found")
'''
'''
import re

pattern = r'[0-9]'
text = 'code123gnan'

res = re.search(pattern,text)

print(res.group() if res else "Pattern Not Found")
'''
'''
import re

pattern = r'[0-9]{2}'
text = '781227525 mysql text writr @@ ## $$'

res = re.findall(pattern,text)

print(res)
'''
'''
import re

pattern = r'[0-9]{2}'
text = '781227525 mysql text writr @@ ## $$'

res = re.finditer(pattern,text)
for i in res:
    print(i.group(),i.start())

    
 '''
'''  
import re

pattern = r'[0-9]{2}'
text = '781227525 mysql text writr @@ ## $$'

res = re.split(pattern,text)

print(res)
 '''

'''
import re

pattern = r'[0-9]{2}'
text = 'my3hd67 hu6 n6n j8k4  ojf99 '

res = re.sub(pattern,'*',text)

print(res)
'''
'''
import re

pattern = r'h.t'
text = 'hip hot h2t hit hat hippp hayy'

res = re.findall(pattern,text)

print(res)
'''
'''
import re

pattern = r'^[a-z]'
text = 'hip hot h2t hit hat hippp hayy'

res = re.findall(pattern,text)

print(res)
'''
'''
import re

pattern = r'[a-z]$'
text = 'hip hot h2t hit hat hippp hayy'

res = re.findall(pattern,text)

print(res)
'''
'''
import re

pattern = r'ab*'
text = ' ab abb abbb abbb abbb abbbbb abbbbbb abd abc bab cba bbc bacc ba cbba bcc'

res = re.findall(pattern,text)

print(res)
'''
'''
import re

pattern = r'ab?'
text = ' ab abb abbb abbb abbb abbbbb abbbbbb abd abc bab cba bbc bacc ba cbba bcc'

res = re.findall(pattern,text)

print(res)
'''
import re

pattern = r'0 | 1'
text = '111 0000 101 201  222 333 444 555 666 777 888'

res = re.findall(pattern,text)

print(res)


