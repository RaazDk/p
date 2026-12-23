even = [2,4,6,8,10,12,14,16]
odd  = [1,3,5,7,9,11,13]

#oldway
es = list(map(lambda e:e**2,even))
print(es)

#comprehension

r = [e**2 for e in even]
print(r)

## oldway with filter functiomn

es1 = list(map(lambda e:e**2,filter(lambda e: e>4 and e<10,even)))
print(es1)

##comprehension style filtering
es2 = [e**2 for e in even if e >4 and e<10]
print(es2)