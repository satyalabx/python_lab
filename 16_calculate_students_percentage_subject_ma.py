a = int(input("enter a first subject :"))
b = int(input("enter a second subject :"))
c = int(input("enter a third subject :"))
d = int(input("enter a fourth subject :"))
e = int(input("enter a fifth subject :"))
maxTotal = 500
total = a+b+c+d+e
percentage = (total/maxTotal)*100
print("total marks:",total,"/",maxTotal)
print("percentage :",percentage,"%")