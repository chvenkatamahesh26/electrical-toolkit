def logic_gates():
    def and_gate(a,b):
        return a and b
    def or_gate(a,b):
        return a or b
    def not_gate(a):
        return 1 if a==0 else 0
    def nand_gate(a,b):
        return 0 if a and b==1 else 1
    def nor_gate(a,b):
        return 0 if a or b==1 else 1 
    def xor_gate(a,b):
        return 1 if a!=b else 0
    def xnor_gate(a,b):
        return 1 if a==b else 0
    while True:
        print("===============================")
        print("DIGITAL LOGOC GATE SIMULATOR")
        print("===============================")


        print("1.AND GATE")
        print("2.OR GATE")
        print("3.NOT GATE")
        print("4.NAND GATE")
        print("5.NOR GATE")
        print("6.XOR GATE")
        print("7.XNOR GATE")
        print("8.TRUTH TABLE")
        print("9.EXIT")

        choice=int(input("enter your choise between 1 to 9:"))
        if choice<=9:
            if choice==1:
                print("===========AND GATE===========")
                a=int(input("enter binary value of A(0/1):"))
                if a==0 or a==1:
                    b=int(input("enter binary value of B(0/1):"))
                    if b==0 or b==1:
                        print("AND gate output:",and_gate(a,b))
                        asking=input("Do you want truth table for all possibilities of inputs A and B:")
                        if asking.lower()=="yes" or asking.lower()=="y":
                            print("===========AND GATE===========")
                            print("A B | Y")
                            print("--------")
                            for a in [0,1]:
                                for b in [0,1]:
                                    print(a, b, "|" , and_gate(a,b))
                        else:
                            print("previous output:",and_gate(a,b))
                    else:
                        print("Invalid B value entered!!")
                else:
                    print("Invalid A value entered")


            elif choice==2:
                print("===========OR GATE===========")
                a=int(input("enter binary value of A(0/1):"))
                if a==0 or a==1:
                    b=int(input("enter binary value of B(0/1):"))
                    if b==0 or b==1:
                        print("OR gate output:",or_gate(a,b))
                        asking=input("Do you want truth table for all possibilities of inputs A and B:")
                        if asking.lower()=="yes" or asking.lower()=="y":
                            print("===========OR GATE===========")
                            print("A B | Y")
                            print("---------")
                            for a in [0,1]:
                                for b in [0,1]:
                                    print(a, b, "|" , or_gate(a,b))
                        else:
                            print(or_gate(a,b))
                    else:
                        print("Invalid B value entered!!")
                else:
                    print("Invalid A value entered")

            elif choice==3:
                print("===========NOT GATE===========")
                a=int(input("enter binary value of A(0/1):"))
                print("NOT gate output:",not_gate(a))
                asking=input("Do you want truth table for all possibilities of inputs A and B:")
                if asking.lower()=="yes" or asking.lower()=="y":
                    print("===========NOT GATE===========")
                    print("A | Y")
                    print("--------")
                    for a in [0,1]:
                        print(a,  "|" , not_gate(a))
                else:
                    print("ok")
            elif choice==4:
                print("===========NAND GATE===========")
                a=int(input("enter binary value of A(0/1):"))
                if a==0 or a==1:
                    b=int(input("enter binary value of B(0/1):"))
                    if b==0 or b==1:
                        print("NAND gate output:",nand_gate(a,b))
                        asking=input("Do you want truth table for all possibilities of inputs A and B:")
                        if asking.lower()=="yes" or asking.lower()=="y":
                            print("===========AND GATE===========")
                            print("A B | Y")
                            print("--------")
                            for a in [0,1]:
                                for b in [0,1]:
                                    print(a, b, "|" , nand_gate(a,b))
                        else:
                            print(nand_gate(a,b))
                    else:
                        print("Invalid B value entered!!")
                else:
                    print("Invalid A value entered")

            elif choice==5:
                print("===========NOR GATE===========")
                a=int(input("enter binary value of A(0/1):"))
                if a==0 or a==1:
                    b=int(input("enter binary value of B(0/1):"))
                    if b==0 or b==1:
                        print("NOR gate output:",nor_gate(a,b))
                        asking=input("Do you want truth table for all possibilities of inputs A and B:")
                        if asking.lower()=="yes" or asking.lower()=="y":
                            print("===========NOR GATE===========")
                            print("A B | Y")
                            print("--------")
                            for a in [0,1]:
                                for b in [0,1]:
                                    print(a, b, "|" , nor_gate(a,b))
                        else:
                            print(nor_gate(a,b))
                    else:
                        print("Invalid B value entered!!")
                else:
                    print("Invalid A value entered")

            elif choice==6:
                print("===========XOR GATE===========")
                a=int(input("enter binary value of A(0/1):"))
                if a==0 or a==1:
                    b=int(input("enter binary value of B(0/1):"))
                    if b==0 or b==1:
                        print("XOR gate output:",xor_gate(a,b))
                        asking=input("Do you want truth table for all possibilities of inputs A and B:")
                        if asking.lower()=="yes" or asking.lower()=="y":
                            print("===========XOR GATE===========")
                            print("A B | Y")
                            print("--------")
                            for a in [0,1]:
                                for b in [0,1]:
                                    print(a, b, "|" , xor_gate(a,b))
                        else:
                            print(xor_gate(a,b))
                    else:
                        print("Invalid B value entered!!")
                else:
                    print("Invalid A value entered")

            elif choice==7:
                print("===========XNOR GATE===========")
                a=int(input("enter binary value of A(0/1):"))
                if a==0 or a==1:
                    b=int(input("enter binary value of B(0/1):"))
                    if b==0 or b==1:
                        print("XNOR gate output:",xnor_gate(a,b))
                        asking=input("Do you want truth table for all possibilities of inputs A and B:")
                        if asking.lower()=="yes" or asking.lower()=="y":
                            print("===========XNOR GATE===========")
                            print("A B | Y")
                            print("--------")
                            for a in [0,1]:
                                for b in [0,1]:
                                    print(a, b, "|" , xnor_gate(a,b))
                        else:
                            print(xnor_gate(a,b))
                    else:
                        print("Invalid B value entered!!")
                else:
                    print("Invalid A value entered")

            elif choice==8:
                print("===========AND GATE===========")
                print("A B | Y")
                print("--------")
                for a in [0,1]:
                    for b in [0,1]:
                        print(a, b, "|" , and_gate(a,b))


                print("===========OR GATE===========")
                print("A B | Y")
                print("--------")
                for a in [0,1]:
                    for b in [0,1]:
                        print(a, b, "|" , or_gate(a,b))

                print("===========NOT GATE===========")
                print("A | Y")
                print("--------")
                for a in [0,1]:
                    print(a,  "|" , not_gate(a))


                print("===========NAND GATE===========")
                print("A B | Y")
                print("--------")
                for a in [0,1]:
                    for b in [0,1]:
                        print(a, b, "|" , nand_gate(a,b))


                print("===========NOR GATE===========")
                print("A B | Y")
                print("--------")
                for a in [0,1]:
                    for b in [0,1]:
                        print(a, b, "|" , nor_gate(a,b))


                print("===========XOR GATE===========")
                print("A B | Y")
                print("--------")
                for a in [0,1]:
                    for b in [0,1]:
                        print(a, b, "|" , xor_gate(a,b))


                print("===========XNOR GATE===========")
                print("A B | Y")
                print("--------")
                for a in [0,1]:
                    for b in [0,1]:
                        print(a, b, "|" , xnor_gate(a,b))

    
        
            else:
                print("Thank you!! returning to main menu")
                break

        else:
            print("invalid choise!!") 
def number_system():
    while True:
        print("=========================")
        print("NUMBER SYSTEM CONVERTER")
        print("=========================")
        print("1. Decimal to Binary")
        print("2. Decimal to Octal")
        print("3. Decimal to Hexadecimal")
        print("4. Binary to Decimal")
        print("5. Binary to Octal")
        print("6. Binary to Hexadecimal")
        print("7. Octal to Decimal")
        print("8. Octal to Binary")
        print("9. Hexadecimal to Decimal")
        print("10. Hexadecimal to Binary")
        print("11. 1's Complement")
        print("12. 2's Complement")
        print("13. Exit")


        choice=int(input("enter tour choice between 1 to 13:"))
        if choice<=13:
            if choice==1:
                decimal=int(input("enter decimal number:"))
                binary=bin(decimal)
                print("Binary value of",decimal,"is",binary[2:])
            elif choice==2:
                decimal=int(input("enter decimal number:"))
                octal=oct(decimal)
                print("Octal value of",decimal,"is",octal[2:])
            elif choice==3:
                decimal=int(input("enter decimal value:"))
                hexadecimal=hex(decimal)
                print("Hexadecimal value of",decimal,"is",hexadecimal[2:])
            elif choice==4:
                binary=input("enter binary value:")
                decimal=int(binary,2)
                print("Decimal value of ",binary,"is",decimal)
            elif choice==5:
                binary=input("enter binary value:")
                decimal=int(binary,2)
                octal=oct(decimal)
                print("Octal value of",binary,"is",octal[2:])
            elif choice==6:
                binary=input("enter binary value:")
                decimal=int(binary,2)
                hexadecimal=hex(decimal)
                print("Hexadecimal value of",binary,"is",hexadecimal[2:])
            elif choice==7:
                octal=input("enter octal value:")
                decimal=int(octal,8)
                print("Decimal value of",octal,"is",decimal)
            elif choice==8:
                octal=input("enter octa value:")
                decimal=int(octal,8)
                binary=bin(decimal)
                print("binary value of",octal,"is",binary[2:])
            elif choice==9:
                hexa=input("enter hexadecimal value:")
                decimal=int(hexa,16)
                print("Decimal value of",hexa,"is",decimal)
            elif choice==10:
                hexa=input("enter hexadecimal value:")
                decimal=int(hexa,16)
                binary=bin(decimal)
                print("binary value of",hexa,"is",binary[2:])
            elif choice==11:
                binary=input("enter binary value:")
                ones=""
                for bit in binary:
                    if bit=="0":
                        ones+="1"
                    else:
                        ones+="0"
                print("1's complement if",binary,"is",ones)
            elif choice==12:
                binary=input("enter binary value:")
                ones=""
                for bit in binary:
                    if bit=="0":
                        ones+="1"
                    else:
                        ones+="0"
                twos=bin(int(ones,2)+1)
                print("2's complement of",binary,"is",twos[2:])
            else:
                print("Thank you!! returning to main menu")
                break
        else:
            print("Invalid choice")


def ohms_law():
    def voltage(current,resistance):
        return current*resistance
    def current(voltage,resistance):
        return voltage/resistance
    def resistance(voltage,current):
        return voltage/current
    def power1(voltage,current):
        return voltage*current
    def power2(current,resistance):
        return current**2*resistance
    def power3(voltage,resistance):
        return voltage**2/resistance
    def resinseries(n):
        total=0
        for i in range(n):
            r=float(input(f"enter resistance R{i+1}:"))
            total+=r
        #print("Equvuvalent resistance=",round(total,2))
            print("Total resistance:",total)
            return "thankyou" 
    def resinparallel(x):
        total=0
        for i in range(x):
            r=float(input(f"enter resistance R{i+1}:"))
            if r==0:
                print("resistance cannot be zero!!")
                total=None
                break
                total+=1/r
            if total is not None:
                req=1/total
                print("equivalent resistance:",round(req,3))
    print("===============================")
    print("OHM'S LAW AND POWER CALCULATION")

    print("===============================")
    print("1.find voltage")
    print("2.find current")
    print("3.find resistance")
    print("4.find power")
    print("5.Resistance in series")
    print("6.Resistance in parallel")
    print("7.Exit")
    choice=int(input("enetr your choice:"))
    if choice<=7:
        if choice==1:
            current=float(input("enter the value of current(A):"))
            resistance=float(input("enter the value of resistance(K'ohms):"))
            print("Voltage=",round(voltage(current,resistance),3),"volts")
        elif choice==2:
            voltage=float(input("enter the value of voltage(V):"))
            resistance=float(input("enter the value of resistance(K'ohms):"))
            if resistance>0:
                print("Current=",round(current(voltage,resistance),3),"Amps")
            else:
                print("resistance cannot be zero!!")
        elif choice==3:
            voltage=float(input("enter the value of voltage(V):"))
            current=float(input("enter the value of current(A):"))
            print("Resistance=",round(resistance(voltage,current),2),"ohms")
        elif choice==4:
            print("Select formula")
            print("1.P=V*I")
            print("2.P=I**2*r")
            print("3,p=V**2/R")
            formula=int(input("enter your choise for power calculation:"))
            if formula<=3:
                if formula==1:
                    voltage=float(input("enter the value of voltage(V):"))
                    current=float(input("enter the value of current(A):"))
                    print("Power=",round(power1(voltage,current),3),"watts")
                elif formula==2:
                    current=float(input("enter the value of current(A):"))
                    resistance=float(input("enter the value of resistance(K'ohms):"))
                    print("Power=",round(power2(current,resistance),3),"watts")
                elif formula==3:
                    voltage=float(input("enter the value of voltage(V):"))
                    resistance=float(input("enter the value of resistance(K'ohms):"))
                    print("Power=",round(power3(voltage,resistance),3),"watts")
            else:
                print("invalid choice!!")
        elif choice==5:
            n=int(input("enter no.of resistors:"))
            print(resinseries(n))
        elif choice==6:
            x=int(input("enter no.of ressitors:"))
            print(resinparallel(x))
        else:
            print("Thank you!! returning to main menu")
            return
    else:
        print("Invalid choice")

def resistor_color_code():
    colors={"black":0,
            "brown":1,
            "red":2,
            "orange":3,
            "yellow":4,
            "green":5,
            "blue":6,
            "violet":7,
            "grey":8,
            "white":9}
    multiplier={
            "black":1,
            "brown":10,
            "red":100,
            "orange":1000,
            "yellow":10000,
            "green":100000,
            "blue":1000000,
            "violet":10000000,
            "grey":100000000,
            "white":1000000000,
            "gold":0.1,
            "silver":0.01
                
    }

    tolerance={
            "brown":"±1%",
            "red":"±2%",
            "green":"±0.5%",
            "blue":"±0.25%",
            "violet":"±0.1%",
            "grey":"±0.05%",
            "gold":"±5%",
            "silver":"±10%",
            "none":"±20%"
    }
    print("===============================")
    print("RESISTOR COLOUR CODE CALCULATOR")
    print("===============================")
    print("1.4-BAnd resistor")
    print("2.Exit")

    choice=int(input("enter your choice:"))
    if choice<=2:
        if choice ==1:
            print("\nAvailable Colors")
            print("----------------")
            print("Black Brown Red Orange Yellow")
            print("Green Blue Violet Grey White")
            print("Gold Silver")

            band1 = input("\n1st Band: ").lower()
            band2 = input("2nd Band: ").lower()
            band3 = input("Multiplier Band: ").lower()
            band4 = input("Tolerance Band: ").lower()

            if (band1 in colors and band2 in colors and band3 in multiplier and band4 in tolerance):
                    value = (colors[band1] * 10 + colors[band2]) * multiplier[band3]
                    print(f"\nResistance Value: {value} ohms {tolerance[band4]}")
            else:
                print("\nInvalid color input. Please enter valid colors.")
        else:
            print("Exiting the program.")
            return
    else:
        print("Invalid choice. Please select a valid option.")


while True:
    print("===============================")
    print("ELECTRICAL ENGINEERING TOOLKIT")
    print("===============================")
    print("1. Logic Gates")
    print("2. Number System Converter")
    print("3. Ohm's Law and Power Calculation")
    print("4. Resistor Color Code Calculator")
    print("5. Exit")

    choice = int(input("Enter your choice (1-5): "))

    if choice == 1:
        logic_gates()
    elif choice == 2:
        number_system()
    elif choice == 3:
        ohms_law()
    elif choice == 4:
        resistor_color_code()
    elif choice == 5:
        print("Exiting the program.")
        break
    else:
        print("Invalid choice. Please select a valid option.")
