price = float(input("enter a price :"))
quantity = int(input("enter a quantity :"))

total_bill = price*quantity
gst_amount = total_bill*0.05
bill_with_gst = total_bill+gst_amount

print("Total bill:",total_bill)
print("Bill with GST:",bill_with_gst)