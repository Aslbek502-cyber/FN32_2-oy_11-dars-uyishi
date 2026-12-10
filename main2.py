numbers = (12, 7, 24, 9, 15, 30, 4, 18)

tup = ()
for i in numbers:
  if i > 10:
   tup += (i,)
    
print(tuple(tup))