# Silvia | lab 4 | intro to python 
ages = [17, 11, 25, 13, 9]
for age in ages:
    if age >= 13:
        print(f"{age} - acces granted")
    else: 
        print(f"{age} - too young")
            #25 will get access granted and 11 will get too young.

       #ticket 2      
#set up a control variable
# keep_checking = yes

while keep_checking == "yes":
    print ("please enter in an age:")
    age = input()
    #check is age is 13 or older and print the result
    if int(age) >= 13:
        print(f"{age}: Access granted!")
    else:
        print(f"{age}: Too young!")
            # ask if they want to check another age
        print("would you lie to check another age?")
            #store their answer in keep_checking
        keep_checking = input().lower()

# Ticket 3
while True:
    #ask the user an age or type "stop"
    answer = input("enter an age or type 'age': ")
    #if they type "stop", break out of the loop
    if answer == "stop":
        break
# Otherwise check the age and print the result
    elif int(answer) >= 13:
        print("welcome back")
    else:
        print("sorry, too young")

#ticket 4
def can_acccess(age):
    is age >= 13:
    return true
    else:
        return False
        for age in ages:
            if can_access(age):
                print(f"{age}: access granted!")
            else:
                print(f"{age:} Too young!")

#Ticket 5
def signup_report(ages):
    approved = 0
    print("--- streampass signpass signup report ---")
    for number, age in enumerate (ages, start=1): 
                                # (1, 15,) (11, 25), (13, 9) ...
    if can_access(age) == true: # if age >= 13:
        print(f"signup #{number} | age {age} - access granted!")
        approved += 1 #appproved = approved + 1
        else # if age is less than 13
        print(f"signup #{number} | age {age} - too young")
        print(f"approved: {approed} out of {len (ages)}")

signup_report(signups)











