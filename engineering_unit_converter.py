print("\tEngineering Unit Converter")
print("This program converts units to another unit.")

print("\nThese are the kind of quantities available: ")
print("Mass, Weight, Length, Temperature, Velocity, and Acceleration.", end = "")

print("\n")

quantity = input("What kind of quantity? ").lower().strip()

mass = [" 1. kg > g", " 2. g > kg"]
weight = [" 1. lb > N", " 2. N > lb"] 
length = [" 1. ft > m", " 2. m > ft"]
temperature = [" 1. °C > K", " 2. K > °C", " 3. K > °F", " 4. °F > K", " 5. °C >°F", " 6. °F > °C"]
velocity = [" 1. ft/s > m/s", " 2. m/s > ft/s", " 3. ft/s > km/h", " 4. km/hr > ft/s", " 5. m/s > km/h", " 6. km/h > m/s",]
acceleration = [" 1. m/s² > ft/s²", " 2. ft/s² > m/s²"]

if quantity == "mass":
    print("These are the options for mass:", mass)
    input("Simply enter \"1\" for option 1, \"2\" for option 2 and so on. \
Press the enter key to continue the program.\n")
    from_to = int(input("Choose your preferred unit to convert from and to (1 or 2): "))
    
    
    if from_to == 1:
            value = float(input("Enter the value: "))
            result = value * 1000
            result = round(result,2)
            print("Converted: ", result,  "g", sep = "")
            
    elif from_to == 2:
         value = float(input("Enter the value: "))
         result = value /1000
         result = round(result,2)
         print("Converted: ", result, "kg", sep = "")
    else:
         print("\nInvalid conversation, please check your units.")
         
        
if quantity == "weight":
    print("These are the options for weight:", weight)
    input("Simply enter \"1\" for option 1, \"2\" for option 2. \
Press the enter key to continue the program.")
    from_to = int(input("Choose your preferred unit to convert from and to (1 or 2): "))
    if from_to == 1:
            value = float(input("Enter the value: "))
            result = value * 4.44822
            result = round(result,2)
            print("Converted: ", result,  "N", sep = "")
            
    elif from_to == 2:
         value = float(input("Enter the value: "))
         result = value * 0.224809
         result = round(result,2)
         print("Converted: ", result, "lb", sep = "")
    else:
         print("\nInvalid conversation, please check your units.")
         

if quantity == "length":
    print("These are the options for length:", length)
    input("Simply enter \"1\" for option 1, \"2\" for option 2.\
Press the enter key to continue the program.")
    from_to = int(input("Choose your preferred unit to convert from and to (1 or 2): "))
    

    if from_to == 1:
            value = float(input("Enter the value: "))
            result = value * 0.3048
            result = round(result,2)
            print("Converted: ", result,  "m", sep = "")
            
    elif from_to == 2:
         value = float(input("Enter the value: "))
         result = value * 3.28048
         result = round(result,2)
         print("Converted: ", result, "ft", sep = "")
    else:
         print("\nInvalid conversation, please check your units.")


        
if quantity == "temperature":
    print("These are the options for temperature:", temperature)
    input("\nSimply enter \"1\" for option 1, \"2\" for option 2 and so on. \
Press the enter key to continue the program.\n")
    from_to = int(input("Choose your preferred unit to convert from and to (From 1 to 6): "))
    
    if from_to == 1:
            value = float(input("Enter the value: "))
            result = value + 273.15
            result = round(result,2)
            print("Converted: ", result,  "K", sep = "")
            
    elif from_to == 2:
         value = float(input("Enter the value: "))
         result = value - 273.15
         result = round(result,2)
         print("Converted: ", result, "°C", sep = "")
         
         
    elif from_to == 3:
        value = float(input("Enter the value: "))
        result = (value - 32) * (5 /9) + 32
        result = round(result,2)
        print("Converted: ", result, "°F", sep = "")
        
    elif from_to == 4:
        value = float(input("Enter the value: "))
        result = (value - 32) * (5/9) +273.15
        result = round(result,2)
        print("Converted: ", result, "K", sep = "")
        
    elif from_to == 5:
        value = float(input("Enter the value: "))
        result = ((value * 9)/5) + 32
        result = round(result,2)
        print("Converted: ", result, "°F", sep = "")
        
    elif from_to == 6:
        value = float(input("Enter the value: "))
        result = ((value - 32) * 5) / 9
        result = round(result,2)
        print("Converted: ", result, "°C", sep = "")
        
    else:
        print("\nInvalid conversation, please check your units.")

  
if quantity == "velocity":
    print("These are the options for velocity:", velocity)
    input("Simply enter \"1\" for option 1, \"2\" for option 2 and so on. \
Press the enter key to continue the program.")
    from_to = int(input("Choose your preferred unit to convert from and to (1 to 6): "))
    
    if from_to == 1:
            value = float(input("Enter the value: "))
            result = value * 0.3048
            result = round(result,3)
            print("Converted: ", result,  "m/s", sep = "")
            
    elif from_to == 2:
         value = float(input("Enter the value: "))
         result = value * 3.28084
         result = round(result,3)
         print("Converted: ", result, "f/s", sep = "")
        
    elif from_to == 3:
        value = float(input("Enter the value: "))
        result = value * 1.09728
        result = round(result,3)
        print("Converted: ", result, "km/h", sep = "")
        
    elif from_to == 4:
        value = float(input("Enter the value: "))
        result = value * 0.911344
        result = round(result,3)
        print("Converted: ", result, "ft/s", sep = "")  
        
    elif from_to == 5:
        value = float(input("Enter the value: "))
        result = value * 3.6
        result = round(result,3)
        print("Converted: ", result, "km/h", sep = "")  
        
    elif from_to == 6:
        value = float(input("Enter the value: "))
        result = value * 0.27778
        result = round(result,2)
        print("Converted: ", result, "m/s", sep = "")
        
    else:
         print("\nInvalid conversation, please check units.")     



if quantity == "acceleration":
    print("These are the options for acceleration:",acceleration)
    print()
    input("Simply enter \"1\" for option 1, \"2\" for option 2. \
Press the enter key to continue the program.")
    from_to = int(input("Choose your preferred unit to convert from and to (1 or 2): "))
    
    if from_to == 1:
            value = float(input("Enter the value: "))
            result = value * 3.28084
            result = round(result,3)
            print("Converted: ", result,  "ft/s²", sep = "")
            
    elif from_to == 2:
         value = float(input("Enter the value: "))
         result = value * 0.3048
         result = round(result,3)
         print("Converted: ", result, "m/s²", sep = "")
     
    else:
         print("\nInvalid results, please check unit conversation.")
