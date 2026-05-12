# # q1

# s1=int(input("Enter string: "))
# special_char=['!', '@', '#', '$', '%', '^', '&', '*', '(', ')']
# counter=0
# for e in s1:
#     if e in special_char:
#         counter=counter+1
#         break
# if counter>0:
#     print("true")
# else:
#     print("false")


# # q2
# s2=input("Enter string: ")
# s3=input("Enter checking character: ")
# for e in s2:
#     if e in s3:
#         print("true")
#         break
# else:
#     print("false")

# # q3

# name = input("Enter your name: ")

# vowel=['a', 'e', 'i', 'o', 'u']

# for e in name:
#     if e in vowel:
#         print("true")
#         break
# else:
#     print("false")

# # q4

# word = input("Enter word: ")
# counter2=0
# for e in word:
#     if e in vowel:
#         counter2=counter2+1
# print(counter2)


# q5

string = list(input("Enter string: "))
i=0
j=len(string)-1
while i<len(string)//2:
    temp=string[i]
    string[i]=string[j]
    string[j]=temp
    i=i+1
    j=j-1
print(''.join(string))

