List_of_ids=input("enter list of ID:").split()
Initial_set=set(List_of_ids)
duplicate_set=set()
for product in List_of_ids:
    if List_of_ids.count(product)>1:
        duplicate_set.add(product)
res_set=Initial_set-duplicate_set
print(res_set)