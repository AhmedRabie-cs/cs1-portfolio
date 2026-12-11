#BaseConverter.py



"""This program asks the user what number they want converted and what base they want it converted to"""




def BaseConverter(number, base): 
    
    result = "" 
    while number > 0:
        reminder =  number % base
        result = str(reminder) + str(result)
        number = number // base
    
    return result


#main

user_number = int(input("What number do you want converted?"))
user_base = int(input("What base do you want it converted to?"))

convertednumber = BaseConverter(user_number, user_base)

print()
if user_base < 2 or user_base > 9:
    print("Error: This progam only converts to bases 2, 3, 4, 5, 6, 7, 8, 9")

else:
    print(f"{user_number} converted to base {user_base} is:  {convertednumber}")