# ============================================================================================================================================
'''............................................. "                        " ......................................................... '''
'''                                                MULTI GRADE CALCULATOR                                                           '''

# In this projrct we are going to take 2 inputs from the user about its papers and verify its grade .. 

'''if user has 80 plus marks in both papers than ----> GRADE "A"
if user has more than 80 marks in one paper than ---> GRADE "B"
if user has less marks than 80 in both papaer than ---> grade "c" '''

# ============================================================================================================================================

# lets take input from the user.
physics_marks  = int(input("Enter the marks of physics paper : "))
maths_marks    =   int(input("Enter the marks of maths paper : "))

#lets apply the condition .

if physics_marks < 0 or physics_marks > 100 or maths_marks < 0 or maths_marks > 100 :
    print("     invalid input : PLEASE ENTER THE MARKS B/W 0-100 :")
    
elif physics_marks >= 80 and maths_marks >= 80 :
    print("GRADE : A")

elif physics_marks >= 80 or maths_marks >= 80 :
    print("GRADE : B")

else :
    print("GRADE : C")


