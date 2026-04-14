number1=[1,2,3,4]
number2=[4,5,6,7]

result=map(lambda x,y:x+y,number1,number2)
print("addition of two list is",list(result))

numbs=[1,2,3,4,5]
def sr(n):
    return n*n
square=list(map(sr,numbs))
print("square of numbers is",square)