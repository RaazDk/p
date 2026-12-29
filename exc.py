import math
i = input("Enter the numbers")
try:
    sq = math.sqrt(i)
except:
    print ("Invalid data, trying absolute")
    i1 =abs(int(i))
    r = math.sqrt(i1)
    print(r)