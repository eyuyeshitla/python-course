while True:
            
            print('''
            ============ main menu ===================
            ==      1.To perform oparation.         ==
            ==      2.To terminate operation.       ==
            ==========================================
             ''')
            c =int(input("select your choice :"))
            if c ==1:
                n1,n2 =map(int,input("Enter two numbers separeted by space:") .split())
                op =input("enter operator:")

                if op == '+':
                  print("sum:" ,n1 + n2)
                
                elif op == '*':
                  print("product:" ,n1 * n2)
                      

                elif op == '-':
                  print("difference:" ,n1-  n2)
                     

                elif op == ' /':
                  print("quetient:" ,n1 / n2)
                     
                else:
                      print("invalid operator.")
            elif c ==2:
                #   print("The program is terminated.")
                  break
            else:
                  print("Invalid selection.")
                  

            



 
           
                  


