# l1=[20,10,30,40,50]
# # for x in l1:
# #     print(x)

# # l2=[1,2,3.5,"sujay"]
# # for x in l2:
# #     print(x)
# # print(l2)


# #  return the length of the list l1
# len(l1)

# # return the min value int the element 
# min(l1)

# max(l1)

# sum(l1)

# print( sorted(l1))
# print()


# iterable  iterator
# iterator we explicitely implement in class 


# l1=[1,2,3,4];
# print(type(iter(l1)))

# class A:
#     x=10

# iter(A())

# generator

# def f1():
#     yield 10
#     yield 20
#     yield 30
#     yield 40

# print(f1())
# it=f1()
# print(next(it))
# print(next(it))
# print(next(it))
# print(next(it))

# def oddnumber_genarator(n):
#     for i in range(n):
#         yield 2*(i+1) -1
         

# python file handling 

# 1 writing simple text in file 

def writing_file(filename,text):
    f =open(filename,'w')
    f.write(text)
    f.close()

# writing_file("example.txt", "file handling");

# append data in file 
def appendFile(filename,text):
    file=open(filename,"a")
    file.write(text)
    file.close()

# appendFile("example.txt", "appended text");

# readfile  
def readFile(fileName):
    try:
        file=open(fileName,"r")
        content=file.read()
        print(content)
        file.close()
    except FileNotFoundError:
        print("File not found")

# readFile("example.txt")

# search a word in text file 
def search(fileName, word):
    try:
        file=open(fileName,"r")
        line_count = 0
        for line in file.readlines():
            line_count += 1
            word_count = 0
            for w in line.split(" "):
                word_count += 1
                if w==word:
                    return (line_count,word_count)
        else:
            file.close()
            return None
    except FileNotFoundError:
        print("file not found")


print(search("example.txt",'text'))
