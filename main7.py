words = ("kitob", "maktab", "dasturlash", "kompyuter")

unli_harflar = []
for i in words:
  for un in i:
    if un.lower() in "aouei":   
      unli_harflar.append(un)
      
print(unli_harflar)
