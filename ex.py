def estatisticas(nums): 
    total = sum(nums)
    media = total/ len (nums)
    return total, media 


t,m = estatisticas([8,9,7])
print(f"total:{t}, média: {m}")

t1,m1 = estatisticas([1])
print(f"total: {t1}, média : {m1}")
