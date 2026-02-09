import random
import sys





hex_flag = "66 6C 61 67 7B 66 6C 61 67 33 5F 43 5F 32 57 7D"
flag_enc = bytes.fromhex(hex_flag).decode("utf-8")  

key = "enkidu"

def print_flag():
   
    print(flag_enc)


def print_encouragement():
    encouragements = [
        "You can do it!",
        "Keep it up!",
        "Look how far you've come!"
    ]
    print("\n-----------------------------------------------------")
    print(random.choice(encouragements))
    print("-----------------------------------------------------\n")


def main():
    print(
        r'''
    Y
  .-^-.
 /     \      .- ~ ~ -.
()     ()    /   _ _   `.                     _ _ _
 \_   _/    /  /     \   \                . ~  _ _  ~ .
   | |     /  /       \   \             .' .~       ~-. `.
   | |    /  /         )   )           /  /             `.`.
   \ \_ _/  /         /   /           /  /                `'
    \_ _ _.'         /   /           (  (
                    /   /             \  \\
                   /   /               \  \\
                  /   /                 )  )
                 (   (                 /  /
                  `.  `.             .'  /
                    `.   ~ - - - - ~   .'
                       ~ . _ _ _ _ . ~
'''
    )

    print("Welcome to the serpentine encourager!\n")

    while True:
        print("a) Print encouragement")
        print("b) Print flag")
        print("c) Quit\n")

        choice = input("What would you like to do? (a/b/c) ")

        if choice == "a":
            print_encouragement()
        elif choice == "b":
            print('\nOops! I must have misplaced the print_flag function! Check my source code!\n\n')
      
        elif choice == "c":
            sys.exit(0)
        else:
            print('\nInvalid choice. Use "a", "b", or "c"\n')


if __name__ == "__main__":
    main()
