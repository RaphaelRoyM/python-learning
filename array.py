import numpy as np
#1st method
a1=['hello',2,3,5,4]
print(a1)

#2nd method
a = np.array([99, 66, 46])
print(a)

#3rd method
b=[]
print(b)

#append elements to list
b.append(8)
b.append(10)
print(b)
b.append(9)
print(b)
print(b[0])
c=b.pop()
d=b.remove(8)
print(b,c)
#print(type(b))
#print(type(a))#print type of variable
h='hello world'
print(h[2])
#h[2]='g' #strings are immutable
print(h)
l="😁".join(['h','e','l','l','o',' ','g','a','y','s'])
print(l)