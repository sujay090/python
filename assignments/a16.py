# # q1

# # print(tuple(int(x) for x in input("Enter elements separated by space: ").split(",")))


# # q2

# t1=(1,2,3,4)
# print(t1[::-1])

# # q3


# words = ["apple", "ant", "banana", "ball", "cat"]

# new_list = []

# for word in words:
#     placed = False

#     for group in new_list:
#         if group[0][0] == word[0]:   # compare first character
#             group.append(word)
#             placed = True
#             break

#     if not placed:
#         new_list.append([word])

# # convert to tuple
# result = [tuple(group) for group in new_list]

# print(result)

# q4

name="sujaypradhan"
new_list=[]
for e in name:
    new_list.append((e.upper(),ord(e)))


print(new_list)


# q5

t2=(1,2,3,4,5,6,7,8,9,10)
sum=0
for x in t2:
    if x % 2 != 0:
        sum += x

print(sum)