set1={1,2,3,4}
set2={3,4,5,6}
set3=list(zip(set1,set2))
print(set3)

list1=[1,2,3,4]
list2=[5,6,7,8]
for x,y in zip (list1,list2[::-1]):
    print(x,y)

stock={"relience","tata","adani"}
price=[100,200,300]
dict1={stock:price for stock, price in zip(stock,price)}
print(dict1)
