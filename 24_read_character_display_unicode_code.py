char =input("enter a single character:")
if len(char)==1:
    code_point = ord(char)
    print(f"'{char}'= u+{code_point:04X}(decimal{code_point})")
else:
    print("please enter exactly one character:")