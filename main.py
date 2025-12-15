import tkinter as tk

winroot = tk.Tk()
winroot.title('Python Kalkulator')
winroot.geometry("360x550")
winroot.resizable(False, False)
winroot.configure(bg="#1c1c1c")

# Variabel ekspresi global
expression = ""

# Berfungsi untuk memperbarui ekspresi.


def press(num):
    global expression
    expression += str(num)
    equation.set(expression)


def equalpress():
    global expression
    try:
        total = str(eval(expression))
        if total.endswith(".0"):
            total = total[:-2]  # Menghapus .0 untuk bilangan bulat....
        equation.set(total)
        expression = total
    except Exception:
        equation.set("Error")
        expression = ""


def backspace():
    global expression
    expression = expression[:-1]
    equation.set(expression)


# Variabel teks persamaan
equation = tk.StringVar()

# Bidang entri buat (Display)
entry = tk.Entry(winroot, textvariable=equation, font=('Arial', 20),
                 justify='right', bd=10, relief='ridge')
entry.grid(row=0, column=0, columnspan=4, ipadx=8, ipady=15, padx=10, pady=10)

#Tata letak tombol untuk kalkulator
buttons = [
    ('7', 1, 0), ('8', 1, 1), ('9', 1, 2), ('/', 1, 3),
    ('4', 2, 0), ('5', 2, 1), ('6', 2, 2), ('*', 2, 3),
    ('1', 3, 0), ('2', 3, 1), ('3', 3, 2), ('-', 3, 3),
    ('0', 4, 0), ('.', 4, 1), ('+', 4, 2)
]
for (text, row, col) in buttons:
    tk.Button(winroot, text=text, width=5, height=2, font=('Arial', 18),
              command=lambda t=text: press(t)).grid(row=row, column=col, padx=5, pady=5)


tk.Button(winroot, text='⌫', width=5, height=2, font=('Arial', 18),
          bg="#ff0000", fg='white', command=backspace).grid(row=4, column=3, padx=5, pady=5)

tk.Button(winroot, text='=', width=22, height=2, font=('Arial', 18),
          bg="#2CA030", fg='white', command=equalpress).grid(row=5, column=0, columnspan=4, padx=5, pady=10)

winroot.mainloop()
