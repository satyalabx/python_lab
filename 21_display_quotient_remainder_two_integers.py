dividend = int(input("enter a dividend :"))
divisor = int(input("enter a divisor :"))
quotient,remainder = divmod(dividend ,divisor)
print(f"Quotient:{quotient}, Remainder:{remainder}")