store_a={"Electronics", "Books", "Clothing"}
store_b={"Clothing", "Sports", "Toys"}
a=store_a.add("Accessories")
b=store_a.remove("Books")
B=store_a.intersection(store_b)
A=store_a.union(store_b) 
c=f"store_a = {store_a} and store_b={store_b} "
C=len(A)
print(c)
print(C)
