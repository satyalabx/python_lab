value = float(input("enter a value:"))
from_unit = input("enter a from_unit:")
to_unit = input("enter a to_unit:")
if from_unit =="cm" and to_unit =="m":
    result = value/100
elif from_unit =="cm" and to_unit == "km":
    result = value/100000
elif from_unit =="m" and to_unit == "cm":
    result = value*100
elif from_unit =="m" and to_unit == "km":
    result = value/1000
elif from_unit =="km" and to_unit == "m":
    result = value*1000
elif from_unit =="km" and to_unit == "cm":
    result = value*100000
elif from_unit == to_unit:
    result = value
else:
    print("invalid unit")

