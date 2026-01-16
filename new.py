b=[1,2,4,3,5]
size=len(b)
print("the lenth is",size,"\n")
# print(b)
for i in range(0,size):
  j=i
  while j<size:
    print(b[j],end="")
    j+=1
  print()
