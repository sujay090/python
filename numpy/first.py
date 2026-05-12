"""
NumPy is the most basic powerful library that handles huge amounts of data and manipulates it.

"""
import time
n=10000
m1=[[e for e in range(n)] for i in range(n)]
m2=[[e for e in range(n)] for i in range(n)]





'''
start  = time.time()
for i in range(n):
    for j in range(n):
        m1[i][j] += m2[i][j]

end = time.time()
print(f"Time taken: {end - start} seconds")
'''

