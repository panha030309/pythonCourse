def main():

    #step 1: get the user first number
   num1 = float(input("Enter first number: "))

   #step 2: get operator
   operator = input ("Enter operator (+, -, *, /): ")

   #step 3: get the user second number
   num2 = float(input("Enter seconnd number: "))

   #step 4: calculate the result
   if operator =="+":
       result = num1 + num2
       print(f"the result is : {result}")
   elif operator == "-":
        result= num1 - num2
        print(f"The result is : {result}")
   
   elif operator == "*":
       result = num1 * num2
       print(f"The result is : {result}")
   elif operator == "/":
       if num2 !=0:
           result = num1 / num2
           print(f"The result is : {result}")
       else:
           print("Error : Division by zero is not allowed.")
   else:
       print ("Erro: Invalud operator!")
       
if __name__ == "__main__":
    main()
