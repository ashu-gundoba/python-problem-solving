num=[1,2,3,4,5,6]
even=[]
odd=[]
for n in num:
    if n %2==0:
        even.append(n)
    else:
        odd.append(n)
print("even numbers:",even)
print("odd number:",odd)