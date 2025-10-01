import tkinter as tk


root = tk.Tk()
root.geometry("750x450")
root.title("Expenditure Tracker")
root.configure(background="#232323")

title_lbl=tk.Label(root,text="Expenditure Tracker" , bg="#232323" , fg="#ffffff",font=("Arial 15") )
title_lbl.pack(pady=30)

item_lbl=tk.Label(root,text="Item" , bg="#232323" , fg="#ffffff",font=("Arial 15") )
item_lbl.pack(pady=(30 , 5))

item_txt=tk.Entry(root,font=("Arial 15") )
item_txt.pack()

quantity_lbl=tk.Label(root,text="Quantity" , bg="#232323" , fg="#ffffff",font=("Arial 15") )
quantity_lbl.pack(pady=(10 , 5))

quantity_txt=tk.Entry(root,font=("Arial 15") )
quantity_txt.pack()


cost_lbl=tk.Label(root,text="Cost Per Unit" , bg="#232323" , fg="#ffffff",font=("Arial 15") )
cost_lbl.pack(pady=( 10, 5))

cost_txt=tk.Entry(root,font=("Arial 15") )
cost_txt.pack()
# Buttons for add and clear the items 
frame1 = tk.Frame(root , bg="#232323")
add_btn = tk.Button(frame1,text="Add Item" , bg="#232323" , fg="#ffffff",font=("Arial 15"))
add_btn.pack(padx=10 , pady=30 ,side=tk.LEFT)

cls_btn = tk.Button(frame1,text="Clear" , bg="#232323" , fg="#ffffff",font=("Arial 15"))
cls_btn.pack(side=tk.RIGHT)
frame1.pack()
 
#display part of Expenditure 
disp_lbl=tk.Label(root,text="Expenses" , bg="#232323" , fg="#ffffff",font=("Arial 15") )
disp_lbl.pack(pady=5)

heading_lbl=tk.Label(root,text="Item\t\t Quantity\t\t Unit Cost\t\t Total" , bg="#232323" , fg="#ffffff",font=("Arial 15") )
heading_lbl.pack(pady=5)

analyze_btn = tk.Button(root,text="Analyse" , bg="#232323" , fg="#ffffff",font=("Arial 15"))
analyze_btn.pack(pady=20)



root.mainloop()