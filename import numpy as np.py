1#
import random
sett = [1,2,3,4,5]

 
cube = map(lambda sett: sett * random.randint(1,5), set) 

all = list(cube) 
print (all)
2#
def abc(*args): 
  sum = 0  
  for num in args: 
   sum += num 
  return sum
  print (sum)
3# 
def random(a): 
   for i in range(a): 
     yield  i * 2
print (random)