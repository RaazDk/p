a = [4,5,6,7,8,34]
t = a[2:5:2] #[start:end:step]
print(t)

x = a[0::2] #Whole sequencce step 2
print(x)

#revers with  -1 step
e = a[::-1]
print(e)


#with indexes
i = a[4:1:-1]
print(i)

print(a[-1:-4:-1])
#just indexes, just indexes not work for reverse split
print(a[-1:-3:-1])


#assign
m = [40,50,60]
a[2:5] = m
print(a)

#deque does not support slicing

