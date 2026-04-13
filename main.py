import tkinter as tk
window=tk.Tk()
window.title("Interest Calculator")
window.geometry("400x400")

l=tk.Label(window,text="Interest Calculator")
l.pack()
l1=tk.Label(window,text="Enter the principal amount: ")
l1.pack()
e=tk.Entry(window)
e.pack()
l2=tk.Label(window,text="Enter the rate of interest: ")
l2.pack()
e1=tk.Entry(window)
e1.pack()
l3=tk.Label(window,text="Enter the time period in years: ")
l3.pack()
e2=tk.Entry(window)
e2.pack()

def calculate_interest():
    P = float(e.get())
    R = float(e1.get())
    T = float(e2.get())
    interest = (P * R * T) / 100
    result_label = tk.Label(window, text=f"Simple Interest: {interest:.2f}")
    result_label.pack()
    interest1 = P * (1 + R/100)**T - P
    result_label1 = tk.Label(window, text=f"Compound Interest: {interest1:.2f}")
    result_label1.pack()

button=tk.Button(window,text="Calculate Interest",command=calculate_interest)
button.pack(pady=20)



window.mainloop()


    