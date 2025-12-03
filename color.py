from tkinter import *
import math


def click(value):  # এখানে
    ex = entryField.get()  # 789 ex[0:len(ex)-1]
    answer=''
  
    try:
          
        if value == "C":   
            ex = ex[0 : len(ex) - 1]  # 78
            entryField.delete(0, END)
            entryField.insert(0, ex) 
            return
            
        elif value == "CE":
            entryField.delete(0, END)
            return

        elif value == "√":
            answer = math.sqrt(eval(ex))
            
    
        elif value == "π":
            answer = math.pi
            
            
        elif value == "cosθ":
            answer = math.cos(math.radians(eval(ex))) 
            
            
        elif value == "tanθ":
            answer = math.tan(math.radians(eval(ex))) 
            
        
        elif value == "sinθ":
            answer = math.sin(math.radians(eval(ex))) 
            
        
        elif value == "2π":
            answer = 2*math.pi
            
        
        elif value == 'tanh':
            answer = math.tanh(eval(ex))
            
        elif value == 'sinh':
            answer = math.sinh(eval(ex))
            
        elif value == chr(8731):
            answer = eval(ex)**(1/3)
            
            
        elif value == 'x\u02b8': #7**2
            entryField.insert(END,'**')
            return
            
        elif value == "x\u00b3":
            answer = eval(ex) ** 3
            
            
        elif value == "x\u00b2":
            answer = eval(ex) ** 2
            
            
        elif value == "ln":
            answer =math.log(eval(ex))
            
        elif value == "deg":
            answer = math.degrees(eval(ex))
            
        elif value == "rad":
            answer = math.radians(eval(ex))
            
        elif value == "e":
            answer = math.e
            
        elif value == "log10":
            answer = math.log10(eval(ex))
            
        elif value == "log":
             answer = math.log(eval(ex))   # natural log base e

            
        elif value == "x!":
            answer = math.factorial(int(ex))
            
            
        elif value == chr(247): #7/2 = 305
            entryField.insert(END, "/")
            return
        
        elif value =='=':
            answer = eval(ex)

        else:
            entryField.insert(END,value)
            return
            
        # IMPORTANT: final result update
        entryField.delete(0, END)
        entryField.insert(0, answer)

    except Exception as e:
        entryField.delete(0, END)
        entryField.insert(0, "Scientific Error")

    
    
    
root = Tk()
root.title("Smart Calculator")
root.config(bg="orange")
root.geometry("680x486+100+100")


entryField = Entry(
    root,
    font=("arial", 20, "bold"),
    bg="black",
    fg="white",
    bd=10,
    relief=SUNKEN,
    width=30,
)

entryField.grid(row=0, column=1, columnspan=6)

# button text_list scientific
button_text_list = [
    "C","CE","+","√","π","cosθ","tanθ","sinθ","1","2","3",
    "-","2π","cosh","tanh","sinh","4","5","6","*",chr(8731),"x\u02b8","x\u00b3","x\u00b2","7","8","9",chr(247),"ln","deg","rad","e","0",".","%","=","log10","log","(",")","x!"]
# ??????????????Global variable?????????? for ask
rowvalue = 1
columnvalue = 0

# using for loop itaration for taking scientific calculator

for i in button_text_list:

    # button of the key in culculator**
    # here text = i its a variable which is work (button_text_list)
    button = Button(
        root,
        width=5,
        height=2,
        bd=2,
        relief=SUNKEN,
        text=i,
        bg="orange",
        fg="white",
        font=("arial", 18, "bold"),
        activebackground="yellow",
        command=lambda button=i: click(button),
    )

    button.grid(row=rowvalue, column=columnvalue, pady=1)
    columnvalue += 1  # here i itarete this columnvalue+=1
    if columnvalue > 7:
        rowvalue += 1
        columnvalue = 0

root.mainloop()
