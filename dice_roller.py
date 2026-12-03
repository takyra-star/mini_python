import random

def main():
    print ("WELCOME TO DICE ROLLER")
    while True:
        print ()
        print ("Pick what die you want to roll")
        print ("_______________________________")
        print ("1. 6 sided die")
        print ("2. 10 sided die")
        print ("3. 20 sided die")
        print ("4. Exit")
        choice = int(input("Enter selection: "))
        if choice == 1:
            d6 = random.randint(1,6)
            print (f"D6 rolled a {d6}")
        elif choice == 2:
            d10 = random.randint(1,10)
            print (f"D10 rolled a {d10}")
        elif choice == 3:
            d20 = random.randint(1,20)
            print (f"D20 rolled a {d20}")
        elif choice == 4:
            print ("goodbye")
            break
        else:
            print ("invalid entry")
        
    



if __name__=="__main__":
    main()
