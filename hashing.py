n=[5,8,7,1,2,10,6,5,5,7,2,2]
m=[2,8,71,55,6,45,88,77,55,10]
hash_list=[0]*11
for i in n:
    hash_list[i]=hash_list[i]+1
for i in m:
    if i<0 or i>10:
        print(i,"is Not applicable")
    else:
        print("frequency of",i,"is:",hash_list[i])