second = int(input("enter a second:"))
hours = second/3600
remaining_second = second % 3600
minute = remaining_second/60
seconds = remaining_second % 60
print(hours,"hours")
print(minute,"minute")
print(second,"seconds")