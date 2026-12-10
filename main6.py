numbers = ()

for i in range(6):
  son = int(input(f"{i + 1}-sonni kiriting: "))
  numbers += (son,)

yigindi = 0

for son in numbers:
  if son % 2 == 0:
    yigindi += son

print(numbers)
print(yigindi)