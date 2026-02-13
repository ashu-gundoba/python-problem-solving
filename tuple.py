tuple_list=eval(input("enter the list of tuples"))

product=1
for tup in tuple_list:
    if k <len(tup):
        product=product*tup[k]
    else:
        product("invalid k value")
        break