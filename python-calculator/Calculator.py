name=input("What is your name buddy?")
menu="""**PY Calculator**
1.Addition
2.Subtract
3.Multiplication
4.Division
5.Modulus 
6.Power


"""

def get_numbers():
        a =int(input("Enter your first number : "))
        b =int(input("Enter your second number : "))
        return a , b

def addition(a,b):
    return a + b

def subtraction(a,b):
    return a - b

def multiplication(a,b):
    return a * b

def division(a,b):
    if b==0:
        return None 
    
    return a / b 


def modulus(a,b):
    if b==0:
        return None 
    
    return a % b


def power(base , exponent):
    return base**exponent

while True:
    print(menu)

    question1=int(input("So " + name + " What would you like to do your options are : (1 , 2 , 3 , 4 , 5 ,6 ) : \n "))
    
    if question1==1:
        a , b = get_numbers()
        print(f"{name} ,your answer is :{addition(a,b)}" )

    elif question1==2:
        a , b = get_numbers()
        print(f"{name} , your answer is : {subtraction(a,b)} ")
    
    elif question1==3:
        a , b= get_numbers()
        print(f"{name}, your answer is : {multiplication(a,b)}")


    elif question1==4:
       a , b  = get_numbers()
       
       answer = division(a,b)

       if answer is None:
        print("Invalid number please enter something else")
       else:
         print(f"{name}, Your answer is :  {division(a,b)}")

    elif question1==5:
        a , b= get_numbers()
        if b==0:
            print("❌ Cannot calculate modulus with zero. ")
        else:
            print(f"{name}, your answer is : {modulus(a,b)}")

    elif question1==6:
        a = int(input("Enter the first digit : \n"))
        exponent =int(input("Enter the power : "))
        print(f"{name}, your answer is : {power(a,exponent)}")

    else:
        print("Invalid option, please choose between 1 to 6")


    play_again = input("Do another calculation " + name +(" ?\n ") ).strip().lower()
    if play_again !="yes":
        break



feedback=input("It was fun right ," + name + "?")
if "yes" in feedback.lower():
    print("Glad to know that ,lets meet soon bye for now buddy...")
else:
    print("Sorry to hear that we will make sure to improve , bye for now")


        
    


    








