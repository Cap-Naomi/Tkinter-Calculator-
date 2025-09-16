from tkinter import *
import tkinter as tk

def butt_click(number):
    current = display_entry.get()
    display_entry.delete(0, END)
    display_entry.insert(0, str(current) + str(number))
    
def butt_delete():
    current = display_entry.get()
    display_entry.delete(len(current) - 1, END)

def butt_clear():
    display_entry.delete(0, END)

def add_operator(symbol):
    current = display_entry.get()
    display_entry.delete(0, END)
    display_entry.insert(0, str(current) + symbol)

def evaluate_calculation():
    calculation = display_entry.get()
    
    for i in range(len(calculation)):
        if calculation[i] == "×":
            calculation = calculation.replace("×", "*", -1)
        elif calculation[i] == '÷':
            calculation = calculation.replace("÷", "/", -1)
        elif calculation[i] == '^':
            calculation = calculation.replace("^", "**")

    try: # check if invalid calculation
        display_entry.delete(0, END)
        display_entry.insert(0, eval(str(calculation)))
        
    except: # show if error
        display_entry.delete(0, END)
        display_entry.insert(0, "ERROR")

def make_neg():
    current = display_entry.get()
    display_entry.delete(0, END)
    display_entry.insert(0, str(current) + "-")


screen = tk.Tk()
screen.title("Finally, a calculator.")
screen.geometry("450x500")
screen.configure(bg="teal")

frame = tk.Frame(bg= "teal")

#  ipadx and ipady
butt_sizex, butt_sizey = 30, 10
butt_font_size = 18
space = 2.5
butt_color = "white"
opp_butt_color = "#FF8376"

#  getting calc display input for calculations
display_entry = tk.Entry(frame, bg= "lightgreen", width= 17, font= ("Ahoni", 27), justify= "right")
display_entry.grid(row= 0, column=0, columnspan=4, sticky= "news", ipady= 20, padx= 10, pady= 20)
display_entry.config(insertbackground="lightgreen")

#  declaring number buttons (lambda - doesnt run button immediately, waits for user press)
one_butt = tk.Button(frame, text= "1", font= ("arial", butt_font_size), bg= butt_color, command= lambda: butt_click(1)) 
two_butt = tk.Button(frame, text= "2", font= ("arial", butt_font_size), bg= butt_color, command= lambda: butt_click(2))  
three_butt = tk.Button(frame, text= "3", font= ("arial", butt_font_size), bg= butt_color, command= lambda: butt_click(3))  
four_butt = tk.Button(frame, text= "4", font= ("arial", butt_font_size), bg= butt_color, command= lambda: butt_click(4))  
five_butt = tk.Button(frame, text= "5", font= ("arial", butt_font_size), bg= butt_color, command= lambda: butt_click(5)) 

six_butt = tk.Button(frame, text= "6", font= ("arial", butt_font_size), bg= butt_color, command= lambda: butt_click(6)) 
seven_butt = tk.Button(frame, text= "7", font= ("arial", butt_font_size), bg= butt_color, command= lambda: butt_click(7))
eight_butt = tk.Button(frame, text= "8", font= ("arial", butt_font_size), bg= butt_color, command= lambda: butt_click(8))  
nine_butt = tk.Button(frame, text= "9", font= ("arial", butt_font_size), bg= butt_color, command= lambda: butt_click(9))  
zero_butt = tk.Button(frame, text= "0", font= ("arial", butt_font_size), bg= butt_color, command= lambda: butt_click(0))  

# operand buttons 
add_butt = tk.Button(frame, text= "+", font= ("Arial", butt_font_size),
    bg= opp_butt_color, activebackground= "pink",command= lambda: add_operator("+"))
subtract_butt = tk.Button(frame, text= "–", font= ("Arial", butt_font_size),
    bg= opp_butt_color, activebackground= "pink", command= lambda: add_operator("-"))
multiply_butt = tk.Button(frame, text= " × ", font= ("Arial", butt_font_size),
    bg= opp_butt_color, activebackground= "pink",command= lambda: add_operator("×"))
divide_butt = tk.Button(frame, text= "÷", font= ("Arial", butt_font_size),
    bg= opp_butt_color, activebackground= "pink", command= lambda: add_operator("÷"))

delete_butt = tk.Button(frame, text= "del", font= ("Arial", butt_font_size), bg= butt_color, command= butt_delete)
square_butt = tk.Button(frame, text= "x^◻", font= ("Arial", butt_font_size),
    bg= butt_color, command= lambda: add_operator("^"))
clear_butt = tk.Button(frame, text= "CE", font= ("Arial", butt_font_size), bg= butt_color, command= butt_clear)

neg_butt = tk.Button(frame, text= "+/-", font= ("Arial", butt_font_size),
    bg= butt_color, command= lambda: make_neg())
decimal_butt = tk.Button(frame, text= ".", font= ("Arial", butt_font_size),
    bg= butt_color, command= lambda: add_operator("."))
equal_butt = tk.Button(frame, text= "=", font= ("Arial", butt_font_size),
    bg= "red", activebackground= "darkred", command= lambda: evaluate_calculation())


#  placing buttons onto screen in grid 
one_butt.grid(row=2, column=0, ipadx= butt_sizex, ipady= butt_sizey, padx= space, pady= space)
two_butt.grid(row=2, column=1, ipadx= butt_sizex, ipady= butt_sizey, padx= space, pady= space)
three_butt.grid(row=2, column=2, ipadx= butt_sizex, ipady= butt_sizey, padx= space, pady= space)
four_butt.grid(row=3, column=0, ipadx= butt_sizex, ipady= butt_sizey, padx= space, pady= space)
five_butt.grid(row=3, column=1, ipadx= butt_sizex, ipady= butt_sizey, padx= space, pady= space)

six_butt.grid(row=3, column=2, ipadx= butt_sizex, ipady= butt_sizey, padx= space, pady= space)
seven_butt.grid(row=4, column=0, ipadx= butt_sizex, ipady= butt_sizey, padx= space, pady= space)
eight_butt.grid(row=4, column=1, ipadx= butt_sizex, ipady= butt_sizey, padx= space, pady= space)
nine_butt.grid(row=4, column=2, ipadx= butt_sizex, ipady= butt_sizey, padx= space, pady= space)
zero_butt.grid(row=5, column=1, ipadx= butt_sizex, ipady= butt_sizey, padx= space, pady= space)

add_butt.grid(row= 4, column=3, ipadx= 30, ipady= butt_sizey, padx= space, pady= space)
subtract_butt.grid(row= 3, column=3, ipadx= 31, ipady= butt_sizey, padx= space, pady= space)
multiply_butt.grid(row= 2, column=3, ipadx= 23, ipady= butt_sizey, padx= space, pady= space)
divide_butt.grid(row=1, column=3, ipadx= 31, ipady= butt_sizey, padx= space, pady= space)

neg_butt.grid(row= 5, column=0, ipadx= 22, ipady= butt_sizey, padx= space, pady= space)
clear_butt.grid(row= 1, column=0, ipadx= 21, ipady= butt_sizey, padx= space, pady= space)
square_butt.grid(row= 1, column=1, ipadx= 16, ipady= butt_sizey, padx= space, pady= space)
delete_butt.grid(row= 1, column=2, ipadx= 20, ipady= butt_sizey, padx= space, pady= space)
decimal_butt.grid(row= 5, column=2, ipadx= 32, ipady= butt_sizey, padx= space, pady= space)
equal_butt.grid(row= 5, column=3, ipadx= 30, ipady= butt_sizey, padx= space, pady= space)


frame.pack()
screen.mainloop()