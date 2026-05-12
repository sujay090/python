# q1

l1=[1,2,3,4,5,5]
print(sum(l1))

# q2

l1=[1,2,3,4,5,5]
print(sum(l1)/len(l1))

# q3
l2=[]

for x in l1:
    l2.append(x**2)
print(l2)

# q4

print(sorted(l1,reverse=True))

# q5

l3=[]

i=0
while i<len(l2):
    if i%2==0:
        l3.append(l2[i])
    i=i+1
print(l3)