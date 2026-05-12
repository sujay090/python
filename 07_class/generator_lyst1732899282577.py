def oddNumberGenerator(n):
    for i in range(n):
        yield 2*(i+1)-1
    
    



l1=[x for x in oddNumberGenerator(20)]
print(l1)

