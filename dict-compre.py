temp = [30,40,50,60,70,80,90]
dic={t:(t*9/5)+32 for t in temp }
print(dic)

##using lambda


dic = dict(map(lambda t: (t, (t * 9/5) + 32), temp))
print(dic[30])