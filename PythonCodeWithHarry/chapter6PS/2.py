marks1=int(input("enter the marks "))
marks2=int(input("enter the marks "))
marks3=int(input("enter the marks "))

total_percentage=(marks1+marks2+marks3)/300 *100
if(total_percentage>=40 and marks1>=33 and marks2>=33 and marks3>=33 ):
    print("The student is passed with a percentage of",total_percentage )
else:
    print("Failed")
    