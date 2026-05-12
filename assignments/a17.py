# # q1

# l1=[1,2,3,4,1,2,5]

# print(set(l1))

# # q2

# l2=[1,2,3,4,5,6,7,8,9,10]
# t1=set()
# t2=set()
# for x in l2:
#     if x%2==0:
#         t2.add(x)
#     else:
#         t1.add(x)

# print("Odd numbers:", t1)
# print("Even numbers:", t2)

# q3

names=["Alice", "Bob", "Charlie", "David", "Eve"]
pair_list=[]
i=0
while i<len(names):
    j=i+1
    while j<len(names):
        pair_list.append(set([names[i], names[j]]))
        j+=1
    i+=1

print("All pairs:", pair_list)


# q4
