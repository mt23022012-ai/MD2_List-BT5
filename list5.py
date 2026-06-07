# arr= [1,2,3,4,5,6,7,8]
# a=[]
# for i in arr:
#     if i%2 !=0:
#         a.append(i)
# print(a)
# print(min(a))

arr =[1,2,3,4,5,6,7,8]
minOdd = None
for i in arr:
    if i%2 !=0:
        if minOdd is None or minOdd > i:
            minOdd = i
print(minOdd)