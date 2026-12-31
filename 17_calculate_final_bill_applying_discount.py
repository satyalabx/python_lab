total_bill_amount = float(input("enter an amount :"))
discount_percentage = float(input("enter an percentage :"))
discount_amount = (total_bill_amount*discount_percentage)/100
final_bill = (total_bill_amount - discount_amount)
print("discount_amount :",discount_amount)
print("final_bill :",final_bill)