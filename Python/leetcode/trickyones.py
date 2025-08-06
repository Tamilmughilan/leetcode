'''#all elements in x refer to the same list object
#changing one affects all
x = [[0]]*3
x[0][0] = 10

print(x)'''

#modifying tuple
'''
tup = (1,2,[3,4])
tup[2].append(5)
print(tup)'''
 
#integer assignment

x = 10
y = x
y += 1
print(x)