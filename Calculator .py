import tkinter as tk
from tkinter import messagebox

class Calculator(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Calculator")
        self.geometry("320x400")
        self.resizable(False, False)
        self._create_widgets()

    def _create_widgets(self):
        self.expression = ""
        self.input_text = tk.StringVar()

        input_frame = tk.Frame(self, width=312, height=50, bd=0, highlightbackground="black", highlightcolor="black", highlightthickness=1)
        input_frame.pack(side=tk.TOP)

        input_field = tk.Entry(input_frame, font=('arial', 18, 'bold'), textvariable=self.input_text, width=50, bg="#eee", bd=0, justify=tk.RIGHT)
        input_field.grid(row=0, column=0)
        input_field.pack(ipady=10)

        btns_frame = tk.Frame(self, width=312, height=272.5, bg="grey")
        btns_frame.pack()

        buttons = [
            ('C', 1, 0), ('/', 1, 1), ('*', 1, 2), ('-', 1, 3),
            ('7', 2, 0), ('8', 2, 1), ('9', 2, 2), ('+', 2, 3),
            ('4', 3, 0), ('5', 3, 1), ('6', 3, 2), ('=', 3, 3),
            ('1', 4, 0), ('2', 4, 1), ('3', 4, 2), ('.', 4, 3),
            ('0', 5, 0)
        ]

        for (text, row, col) in buttons:
            if text == '0':
                btn = tk.Button(btns_frame, text=text, fg="black", width=21, height=3, bd=0, bg="#fff", cursor="hand2",
                                command=lambda t=text: self._btn_click(t))
                btn.grid(row=row, column=col, columnspan=2, padx=1, pady=1)
            elif text == '=':
                btn = tk.Button(btns_frame, text=text, fg="black", width=10, height=3, bd=0, bg="#eee", cursor="hand2",
                                command=self._evaluate)
                btn.grid(row=row, column=col, padx=1, pady=1)
            elif text == 'C':
                btn = tk.Button(btns_frame, text=text, fg="black", width=10, height=3, bd=0, bg="#eee", cursor="hand2",
                                command=self._clear)
                btn.grid(row=row, column=col, padx=1, pady=1)
            else:
                btn = tk.Button(btns_frame, text=text, fg="black", width=10, height=3, bd=0, bg="#fff", cursor="hand2",
                                command=lambda t=text: self._btn_click(t))
                btn.grid(row=row, column=col, padx=1, pady=1)

    def _btn_click(self, item):
        self.expression += str(item)
        self.input_text.set(self.expression)

    def _clear(self):
        self.expression = ""
        self.input_text.set("")

    def _evaluate(self):
        try:
            result = str(eval(self.expression))
            self.input_text.set(result)
            self.expression = result
        except Exception:
            messagebox.showerror("Error", "Invalid Input")
            self.expression = ""
            self.input_text.set("")

if __name__ == "__main__":
    calc = Calculator()
    calc.mainloop()