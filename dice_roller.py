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
        print ("4. roll multiple of the same dice")
        print ("5. roll multiple of different dice")
        print ("6. Exit")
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
            num = int(input("How many dice do you want to roll?: "))
            print ("1. 6 sided die")
            print ("2. 10 sided die")
            print ("3. 20 sided die")
            die = int(input("Which dice would you like to roll?: "))
            if die == 1:
                total = 0 
                for i in range(num):
                    d6 = random.randint(1,6)
                    print (f"D6 rolled a {d6}")
                    total += d6
                print (f"Total: {total}")
            elif die == 2:
                total = 0
                for i in range(num):
                    d10 = random.randint(1,10)
                    print (f"D10 rolled a {d10}")
                    total += d10
                print (f"Total: {total}")
            elif die == 3:
                total = 0
                for i in range(num):
                    d20 = random.randint(1,20)
                    print (f"D20 rolled a {d20}")
                    total += d20
                print (f"Total: {total}")

        elif choice == 5:
            diff_dice = []
            total = 0
            num = int(input("How many dice do you want to roll?: "))
            print ("1. 6 sided die")
            print ("2. 10 sided die")
            print ("3. 20 sided die")
            for i in range(num):
                die = int(input("Which dice would you like to roll?: "))
                while die < 1 or die > 3:
                    print ("invalid entry")
                    die = int(input("Which dice would you like to roll?: "))

                diff_dice.append(die)
            for die in diff_dice:
                if die == 1:
                   d6 = random.randint(1,6)
                   print (f"D6 rolled a {d6}")
                   total += d6
                elif die == 2:
                    d10 = random.randint(1,10)
                    print (f"D10 rolled a {d10}")
                    total += d10
                elif die == 3:
                    d20 = random.randint(1,20)
                    total += d20
                    print (f"D20 rolled a {d20}")
                
            print (f"Total: {total}")
            
                    
            
        elif choice == 6:
            print ("goodbye")
            break
        else:
            print ("invalid entry")
        
    



if __name__=="__main__":
    main()
