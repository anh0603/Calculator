# calculator_simple.py
import tkinter as tk
from tkinter import ttk, messagebox, scrolledtext
import math

class SimpleCalculator:
    def __init__(self, root):
        self.root = root
        self.root.title("Tool Tính Toán")
        self.root.geometry("600x500")
        self.root.configure(bg='#f0f0f0')
        
        self.current_value = ""
        self.setup_ui()
    
    def setup_ui(self):
        # Entry hiển thị
        self.display_var = tk.StringVar()
        display = tk.Entry(
            self.root,
            textvariable=self.display_var,
            font=("Arial", 20),
            justify='right',
            bd=10,
            relief=tk.GROOVE
        )
        display.pack(fill='x', padx=10, pady=10)
        
        # Frame chứa các nút
        buttons_frame = tk.Frame(self.root)
        buttons_frame.pack(expand=True, fill='both', padx=10, pady=10)
        
        # Các nút bấm
        buttons = [
            '7', '8', '9', '/', 'C',
            '4', '5', '6', '*', '⌫',
            '1', '2', '3', '-', '=',
            '0', '.', '(', ')', '+'
        ]
        
        row, col = 0, 0
        for button in buttons:
            if button == '=':
                btn = tk.Button(
                    buttons_frame,
                    text=button,
                    font=("Arial", 14),
                    bg='#4caf50',
                    fg='white',
                    command=self.calculate
                )
            elif button == 'C':
                btn = tk.Button(
                    buttons_frame,
                    text=button,
                    font=("Arial", 14),
                    bg='#f44336',
                    fg='white',
                    command=self.clear
                )
            elif button == '⌫':
                btn = tk.Button(
                    buttons_frame,
                    text=button,
                    font=("Arial", 14),
                    bg='#ff9800',
                    fg='white',
                    command=self.backspace
                )
            else:
                btn = tk.Button(
                    buttons_frame,
                    text=button,
                    font=("Arial", 14),
                    command=lambda x=button: self.append(x)
                )
            
            btn.grid(row=row, column=col, padx=2, pady=2, sticky='nsew')
            col += 1
            if col > 4:
                col = 0
                row += 1
        
        # Cấu hình grid
        for i in range(6):
            buttons_frame.grid_rowconfigure(i, weight=1)
        for i in range(5):
            buttons_frame.grid_columnconfigure(i, weight=1)
        
        # Frame khoa học
        science_frame = tk.LabelFrame(self.root, text="Hàm khoa học", font=("Arial", 10))
        science_frame.pack(fill='x', padx=10, pady=5)
        
        functions = [
            ('sin', 'sin'), ('cos', 'cos'), ('tan', 'tan'),
            ('√', 'sqrt'), ('x²', '**2'), ('π', 'pi')
        ]
        
        for i, (text, func) in enumerate(functions):
            btn = tk.Button(
                science_frame,
                text=text,
                width=6,
                command=lambda f=func: self.insert_function(f)
            )
            btn.grid(row=i//6, column=i%6, padx=2, pady=2)
    
    def append(self, value):
        self.current_value += str(value)
        self.display_var.set(self.current_value)
    
    def clear(self):
        self.current_value = ""
        self.display_var.set("")
    
    def backspace(self):
        self.current_value = self.current_value[:-1]
        self.display_var.set(self.current_value)
    
    def insert_function(self, func):
        """Chèn hàm toán học"""
        if func in ['sin', 'cos', 'tan', 'sqrt']:
            self.current_value += f"{func}("
        elif func == '**2':
            self.current_value += "**2"
        elif func == 'pi':
            self.current_value += str(math.pi)
        
        self.display_var.set(self.current_value)
    
    def calculate(self):
        """Tính toán kết quả"""
        try:
            # Thay thế ^ bằng **
            expression = self.current_value.replace('^', '**')
            
            # Cho phép các hàm math
            allowed_names = {k: v for k, v in math.__dict__.items() if not k.startswith("__")}
            allowed_names.update({'abs': abs, 'round': round})
            
            # Biên dịch và tính
            code = compile(expression, "<string>", "eval")
            for name in code.co_names:
                if name not in allowed_names:
                    raise NameError(f"Không cho phép {name}")
            
            result = eval(code, {"__builtins__": {}}, allowed_names)
            
            # Hiển thị kết quả
            self.display_var.set(result)
            self.current_value = str(result)
            
        except Exception as e:
            messagebox.showerror("Lỗi", f"Biểu thức không hợp lệ!\n{str(e)}")
            self.clear()

# Chạy ứng dụng
if __name__ == "__main__":
    root = tk.Tk()
    app = SimpleCalculator(root)
    root.mainloop()