from tkinter import *
from PIL import Image, ImageTk  # <-- এই লাইনটি যোগ করতে হবে

def click(value): # এখানে র
    if value == "C":  # যদি user pree the C button & the condition become C is true it will work (delete from the last cherecter)
        ex=entryField.get() # Entry উইজেটে .get() ফাংশনটি ব্যবহার করছেন। এই ধরনের টেক্সট-ভিত্তিক উইজেট থেকে .get() সবসময় "string" (টেক্সট) ভ্যালু রিটার্ন করে। এটি সব ধরনের ভ্যালু (string, int, float, bool) রিটার্ন করতে পারে
        ex=ex[0:len(ex)-1] # এখানের কনচেপটা 0: silicing এর মাধ্যমে উপরের ex variable er ভেলু গুলা string এর মাধ্যমে নিয়ে এসে তার লেন চেক করবে - 1 ব্যাবহার করার মাধ্যমে শেষ থেকে ডিলিট করবে
        entryField.delete(0,END)
        entryField.insert(0,ex)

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



entryField.grid(row=0, column=1, columnspan=8)

# button text_list scientific
button_text_list = [
    "C","CE","+","√","π","cose","tane","sine","1","2","3",
    "-","2π","cosh","tanh","sinh","4","5","6","*",chr(8731),"x\u02b8","x\u00b3","x\u00b2","7","8","9",chr(247),"ln","deg","rad","e","0",".","%","=","log10","log","(",")","x!"]

# ??????????????Global variable?????????? for ask
rowvalue = 1
columnvalue = 0

# using for loop itaration for taking scientific calculator

for i in button_text_list:

    # button of the key in culculator**
    # here text = i its a variable which is work (button_text_list)
    button = Button(root, width=5, height=2, bd=2, relief=SUNKEN, text=i, bg="orange", fg="white",
                font=("arial", 18, "bold"), activebackground="yellow", command=lambda button=i: click(button))
    
    button.grid(row=rowvalue, column=columnvalue, pady=1)
    columnvalue += 1  # here i itarete this columnvalue+=1
    if columnvalue > 7:
        rowvalue += 1
        columnvalue = 0

root.mainloop()
