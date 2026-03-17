file = open("numbers.log","r")
for line in file:
    a,b=line.split()
    a=int(a)
    b=int(b)
    print("Numbers: ", a,b)
    print("Addition: ", a+b)
    print("------------------")
    
