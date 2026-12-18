print("Your health our responsibility")
print("---The no.1 BMI Caluculater---")
print("")
print("Fill in the blanks below...")
a= str(input("Name:"))
b= int(input("Age:"))
c= float(input("Height(m):"))
d= int(input("Weight(kg):"))
print("  ")
e= d/(c*c)

if e<18.5 :
    print("Underweight")
else:
    if e>18.5 and e<24.9 :
        print("Healthy range")
    else:
        if e>25 and e<29.9 :
            print("Overweight")
        else:
            if e>30 :
                print("Obesity")
            else:
                print(" ")

print("Dear",a,"Your BMI:",e)
