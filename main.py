# Constants for font size and spacing
font_size = 20
font_height = font_size
font_width = font_size * (1 - 0.39)

# Constants for bond drawing and spacing
letter_interspacing = 3 * font_size                     #distance between middle of each letter
bond_length = font_size   
bond_space = (letter_interspacing - bond_length) / 2    #the blank space between letter and bond

# Provided function – do not modify
def draw_letter(t, letter):
    height = font_size
    was_down = t.isdown()                               #evaluate if pen is down, store in was_down (True/False)

    t.penup()
    t.setx(t.xcor() - (font_width * 0.6))
    t.sety(t.ycor() - (font_height * 0.8))
    t.write(letter, font=('Courier', font_size))
    t.setx(t.xcor() + (font_width * 0.6))
    t.sety(t.ycor() + (font_height * 0.8))
    
    if was_down:                                        #if true then pen is down
        t.pendown()
    else:                                               #else = pen is up
        t.penup()


def draw_bond(t):
    height = font_size
    was_down = t.isdown()                               #was_down preserves state of pen to avoid errors after calling the function

    t.penup()
    t.forward(bond_space)
    t.pendown()
    t.forward(bond_length)
    t.penup()
    t.forward(bond_space)
    
    if was_down:
        t.pendown()
    else:
        t.penup()

# Exercise 1
def draw_carbon(t):
    """Draws a single CH₂ group (Carbon with 2 Hydrogens)"""
    t.speed(1)

    # Below we are simply calling draw_letter to draw the letters C and H
    # You will need to modify this function to draw the CH₂ group correctly.
    draw_letter(t, 'C')
    t.left(90)
    draw_bond(t)
    
    draw_letter(t, 'H')
    t.left(180)
    t.penup()
    t.forward(letter_interspacing)                          #return to C
    draw_bond(t)
    
    draw_letter(t, 'H')
    t.left(180)
    t.forward(letter_interspacing)                          #return to C
    t.right(90)                                             #back to starting position
   

# Exercise 2
def draw_carbons(t, num_carbons):
    """Draws a straight line of CH₂ groups (without extra Hs at ends)"""

    draw_carbon(t)                                          #starting carbon

    for num in range(num_carbons - 1):                      #minus starting carbon, so duplicates don't happen
        draw_bond(t) 
        draw_carbon(t)


# Exercise 3
def draw_carbon_chain(t, num_carbons):
    """Draws full CH₃–(CH₂)_n–CH₃ style carbon chain"""    
    
    t.penup()
    t.left(180)
    t.forward((letter_interspacing * num_carbons + (num_carbons + 1) * bond_length)/2) #calculate 1/2 length of CH2 chain + side bonds, move that much 
    t.left(180)

    draw_carbon(t)                                          #starting carbon
    t.left(180)
    draw_bond(t)                                            #bond to starting H3
    draw_letter(t, 'H')                                     #H3
    
    t.left(180)
    t.penup()
    t.forward(letter_interspacing)                          #return to C
    draw_bond(t)                                            #draw connecting bond to first CH2 group

    draw_carbons(t, num_carbons)                            #draws chain of CH2 groups

    draw_bond(t)                                            #draw connecting bond to last CH3 group                                         
    draw_carbon(t)                                          #draws CH2
    draw_bond(t)                                            #bond to ending H3
    draw_letter(t, 'H')                                     #H3

    

######
## Instructor UI code.  DO NOT MODIFY 
######

def run_drawing(draw_func, *args):
    """Initializes turtle, executes the given drawing function, and exits on click."""
    import turtle
    screen = turtle.Screen()
    screen.title("Carbon Chain Drawer")
    t = turtle.Turtle()
    
    draw_func(t, *args)
    
    print("The output is saved to output.gif")
    screen.exitonclick()


def main_cli():
    print("\n--- Carbon Chain Drawer ---")
    print("1. Draw CH₂")
    print("2. Draw (CH₂)n")
    print("3. Draw Full Chain")            
    
    choice = input("Select an option (1-3): ").strip()

    if choice == "1":
        run_drawing(draw_carbon)

    elif choice == "2":
        try:
            n = int(input("How many CH₂ units? "))
            if n >= 1:
                run_drawing(draw_carbons, n)
            else:
                print("Please enter an integer >= 1.")
        except ValueError:
            print("Invalid input. Please enter a valid number.")

    elif choice == "3":
        try:
            n = int(input("How many CH₂ units in chain (excluding ends)? "))
            if n >= 0:
                run_drawing(draw_carbon_chain, n)
            else:
                print("Please enter a non-negative integer.")
        except ValueError:
            print("Invalid input. Please enter a valid number.")

    else:
        print("Invalid selection. Please choose a number between 1 and 3.")


if __name__ == "__main__":
    main_cli()