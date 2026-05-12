# q1

# mix_val=[1, 'abc', 'xyz', 'aba', 1221]

# mix_val=[x for x in mix_val if type(x) == int]
# print(mix_val)

# # q2
# frequencies = []
# duplicate_elements = [1,2,2,3,3,3]

# seen = []

# for e in duplicate_elements:
#     if e not in seen:
#         count = duplicate_elements.count(e)
#         frequencies.append(f"{e}:{count}")
#         seen.append(e)

# print(frequencies)


# q3

# fruits=["apple", "banana","zip","max", "date","cherry",]

# i=0

# while i<len(fruits)-1:
#     j=i
#     while j<len(fruits)-1:
#         if fruits[j]>fruits[j+1]:
#             fruits[j], fruits[j+1] = fruits[j+1], fruits[j]
#         j += 1
#     i += 1

# print(fruits)

# q4

# words =["apple", "banana", "cherry","apple"]

# seen=[]

# for word in words:
#     if word not in seen:
#         seen.append(word)
#     else:
#         print(word)
#         break


# q5
# sample=["mass", "fruits", "cherry"]
# count=0
# for e in sample:
#     if 's' in e:
#         count += 1
# print(count)