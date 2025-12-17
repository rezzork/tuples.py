l = [2,6,7,8,9,]
print("og list : ",l)
count = 0
for i in l:
    count += i
avg = count/len(l)
print("sum",count)
print("average",avg)
l.sort
print("smallest element is ",l[0])
print("the last element is ",l[-1])