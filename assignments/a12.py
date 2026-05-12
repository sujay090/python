# # q1

# number=int(input("Enter a number: "))

# i=0
# l1=[]
# while i<number:
#     if i%2==0:
#         l1.append(i)
#     i=i+1
# print(l1)

# q2
number1=int(input("Enter a number: "))
i=0
j=0
k=1
l2=[j,k]
while i<number1-2:
    l2.append(j+k)
    i=i+1
    j=k
    k=l2[i+1]

print(l2)

# q3

def is_prime(num):
    if num < 2:
        return False

    for i in range(2, int(num ** 0.5) + 1):
        if num % i == 0:
            return False
    return True

def first_n_primes(n):
    primes = []
    num = 2

    while len(primes) < n:
        if is_prime(num):
            primes.append(num)
        num += 1

    return primes


n = int(input("Enter N: "))
print(first_n_primes(n))


# q4

m1=[[1,2,3],[4,5,6],[7,8,9]]
m2=[[1,2,3],[4,5,6],[7,8,9]]
m3=[[],[],[]]

i=0

while i<len(m1):
    j=0
    while j<len(m1[i]):
        m3[i].append(m1[i][j] + m2[i][j])
        j=j+1
    i=i+1

print(m3)


# q5
random_list=[1,2,3,4,0,0,4,0]

x1=[]
x2=[]

for e in random_list:
    if e==0:
        x1.append(e)
    else:
        x2.append(e)

