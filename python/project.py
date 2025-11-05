
print("Choose the conversion you want to do below: ")
print("1 - Kg to G")
print("2 - Kg to Pound")
print("3 - Kg to Ounce")
x = int(input())
if x > 3 or x<1:
    print("Error, type a valid option!")
else:
    match x:
     case 1:
        civ = float(input("Type the value in Kg you wish to convert: "))
        result = civ*1000
        print(f"{civ} Kg are {result} grams.")
     case 2:
        civ = float(input("Type the value in Kg you wish to convert: "))
        result = civ*2.20
        print(f"{civ} Kg are {result} Pounds.")
     case 3:
         civ = float(input("Type the value in Kg you wish to convert: "))
         result = civ*35.2
         print(f"{civ} Kg are {result} Ounces.")




        

 
