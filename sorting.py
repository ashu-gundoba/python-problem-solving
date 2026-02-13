products=eval(input("enter the dictionary"))
sort_by=input("Key/Price:").strip().lower()
if sort_by=='KEY':
    sorted_dict=dict(sorted(products.item()))
elif sort_by=="PRICE":
    sorted_dict=dict(sorted(products.item(),key=lambda item:item[1]))
else:
    sorted_dict=products
    print("invalid sort option")
print("sorted dictionaryis:",sorted_dict)


