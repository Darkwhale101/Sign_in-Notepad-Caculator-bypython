import tkinter as tk
from tkinter import *
from tkinter.dialog import *
from tkinter.messagebox import *
from tkinter.filedialog import askopenfilename, asksaveasfilename
from tkinter import ttk, font, messagebox
import math
import ast

root = Tk()
root.title("Phần Mềm Vip Nhất Thế Giới")
root.geometry("1000x1000")
root.configure(bg="lightblue")

x1, y1 = 0, 0  
x2, y2 = 1000, 1000  
center_x = (x1 + x2) // 2
center_y = (y1 + y2) // 2

user_name = Label(text="user name:", font=("Times", 20), bg="lightblue")
user_name.place(x=center_x-170, y=center_y-200)

password = Label(text="password:", font=("Times", 20), bg="lightblue")
password.place(x=center_x-170, y=center_y-150)

enter_user_name = Entry(font=("Times", 18), width=16)
enter_user_name.place(x=center_x-20,y=center_y-195)

enter_password = Entry(font=("Times", 18), width=16, show="●")
enter_password.place(x=center_x-20,y=center_y-145)
def forget_password():
    new_win = Toplevel(root)
    new_win.title("Quên Mật Khẩu")
    new_win.geometry("400x600")
    new_win.configure(bg="lightblue")

    user_name = Label(new_win, text="user name:", font=("Times", 20), bg="lightblue")
    user_name.place(x=50,y=100)

    enter_user_name = Entry(new_win, font=("Times", 18), width=8)
    enter_user_name.place(x=200,y=105)

    button = Button(new_win, text="Quay lại", font=("Times", 16, "bold"), command=root,bg="white")  
    button.place(x=150,y=500)

    def retrieve():
        usn = str(enter_user_name.get())
        with open("data.txt", "r") as f:
            lines = f.readlines()
            for line in lines:
                stored_usn, stored_pw = line.strip().split(",")
                if usn == stored_usn:
                    label = Label(new_win, text=f"Mật khẩu của bạn là: {stored_pw}", font=("Times", 20, "bold"), fg="green", bg="lightblue")
                    label.place(x=70,y=200)
                    break
            else:
                label = Label(new_win, text="user name không tồn tại!", font=("Times", 20, "bold"), fg="red", bg="lightblue")
                label.place(x=50,y=400)
    button = Button(new_win, text="Lấy lại mật khẩu", font=("Times", 16, "bold"), command=retrieve,bg="white")  
    button.place(x=120,y=300)
def sign_up():
    new_win = Toplevel(root)
    new_win.title("Đăng Ký")
    new_win.geometry("400x600")
    new_win.configure(bg="lightblue")

    user_name = Label(new_win, text="user name:", font=("Times", 20, "bold"), bg="lightblue")
    user_name.place(x=50,y=100)

    enter_user_name = Entry(new_win, font=("Times", 18), width=8)
    enter_user_name.place(x=200,y=105)

    password = Label(new_win, text="password:", font=("Times", 20, "bold"), bg="lightblue")
    password.place(x=50,y=160)

    enter_password = Entry(new_win, font=("Times", 18), width=8, show="●")
    enter_password.place(x=200,y=165)

    button = Button(new_win, text="Quay lại", font=("Times", 16, "bold"), command=new_win.destroy,bg="white", border=5)  
    button.place(x=150,y=500)
    def save():
        us_n = str(enter_user_name.get())
        p_w = str(enter_password.get())
        with open("data.txt", "a", encoding="utf-8-sig") as f:
            f.write(us_n + "," + p_w + "\n")
        label = Label(new_win, text="Đăng ký thành công!", font=("Times", 20, "bold"), bg="lightblue", fg="green")
        label.place(x=90,y=400)
    button = Button(new_win, text="Lưu", font=("Times", 16, "bold"), command=save,bg="white", border=5)  
    button.place(x=170,y=300)
def sign_in():
    usn = enter_user_name.get().strip()
    pw = enter_password.get().strip()
    try:
        with open("data.txt", "r", encoding="utf-8-sig") as f:
            lines = f.readlines()
    except FileNotFoundError:
        return
    
    for line in lines:
        saved_user, saved_pass = line.strip().split(",")
        if usn == saved_user and pw == saved_pass:
            notepad()
        elif usn == "" or pw == "":
            label = Label(root, text="Vui lòng nhập user name và mật khẩu!", font=("Times", 30, "bold"), bg="lightblue", fg="red", width=40)
            label.place(x=center_x-450,y=center_y+50)
        else:
            label = Label(root, text="User name hoặc mật khẩu không đúng!", font=("Times", 30, "bold"), bg="lightblue", fg="red", width=40)
            label.place(x=center_x-450,y=center_y+50)
def notepad():
        root.destroy()
        notepad = Tk()
        notepad.title("Notepad")
        notepad.geometry("600x400")

        text_area = Text(notepad)
        text_area.pack(expand=True, fill=BOTH)
        def new_file():
            if askquestion("Xác nhận", "Bạn có muốn tạo file mới không?") == "yes":
                if askquestion("xác nhận lại", "Bạn có thực sự muốn tạo file mới không?") == "yes":
                    if askquestion("xác nhận lần cuối", "Bạn có chắc chắn muốn tạo file mới không?") == "yes":
                        if askquestion("xác nhận cuối cùng", "Nếu file cũ này bạn cần thì bạn đã lưu chưa") == "yes":
                            text_area.delete(1.0, END)
                            showinfo("Thông báo", "File mới đã được tạo")
                        else:
                            return
                    else:
                        return
                else:
                    return
            else:
                return
        def open_file():
            file_path = askopenfilename(defaultextension=".txt",
                                        filetypes=[("Text Documents", "*.txt"), ("All Files", "*.*")])
            if file_path:
                text_area.delete(1.0, END)
                with open(file_path, "r", encoding="utf-8") as file:
                    text_area.insert(1.0, file.read())
        def save_file():
            file_path = asksaveasfilename(defaultextension=".txt",
                                        filetypes=[("Text Documents", "*.txt"), ("All Files", "*.*")])
            if file_path:
                with open(file_path, "w", encoding="utf-8") as file:
                    file.write(text_area.get(1.0, END))
                    showinfo("Thông báo", "File đã được lưu")
        menu_bar = Menu(notepad)
        file_menu = Menu(menu_bar, tearoff=0)
        file_menu.add_command(label="New", command=new_file)
        file_menu.add_command(label="Open", command=open_file)
        file_menu.add_command(label="Save", command=save_file)
        menu_bar.add_cascade(label="File", menu=file_menu)
        file_menu.add_command(label="Calculator", command=caculator)
        notepad.config(menu=menu_bar)
        menu_bar.add_cascade(label="Máy Tính", command=caculator)
        edit_menu = Menu(menu_bar, tearoff=0)

        notepad.mainloop()
def caculator():
    def press(key):
        entry.insert(tk.END, key)
    def clear():
        entry.delete(0, tk.END)
        result_label.config(text="") 
    def calculate():
        try:
            expr = entry.get()
            result = eval(expr)
            result_label.config(text=f"{result}")
        except Exception:
            result_label.config(text="ERROR")

    root = tk.Tk()
    root.title("Máy tính")
    root.configure(bg="gray")

    entry = tk.Entry(root, width=25, font=("Arial", 18), borderwidth=3, relief="ridge", border=7)
    entry.grid(row=0, column=0, columnspan=4, pady=10, padx=10)
    result_label = tk.Label(root, text="", font=("Arial", 20, "bold"), fg="cyan", bg="gray")
    result_label.grid(row=1, column=0, columnspan=4)

    buttons = [
        ('7', 2, 0), ('8', 2, 1), ('9', 2, 2), ('/', 2, 3),
        ('4', 3, 0), ('5', 3, 1), ('6', 3, 2), ('*', 3, 3),
        ('1', 4, 0), ('2', 4, 1), ('3', 4, 2), ('-', 4, 3),
        ('0', 5, 0), ('.', 5, 1), ('+', 5, 2), ('=', 5, 3),
    ]

    for (text, row, col) in buttons:
        if text == '=':
            btn = tk.Button(root, text=text, width=5, height=2, font=("Arial", 14), bg="#4CAF50", fg="white",
                            command=calculate, border=5)
        else:
            btn = tk.Button(root, text=text, width=5, height=2, font=("Arial", 14), bg="lightgray",
                            command=lambda t=text: press(t), border=5)
        btn.grid(row=row, column=col, padx=5, pady=5)
    clear_btn = tk.Button(root, text="C", width=22, height=2, font=("Arial", 14), bg="#f44336", fg="white",
                        command=clear, border=5)
    clear_btn.grid(row=6, column=0, columnspan=4, padx=5, pady=10)

    root.mainloop()
    
button = Button(text="đăng nhập", font=("Times", 16, "bold"), command=sign_in,bg="lime",border=5)  
button.place(x=center_x-200,y=center_y-100)
button = Button(text="Đăng ký", font=("Times", 16, "bold"),command=sign_up, border=5 ,bg="yellow")  
button.place(x=center_x-70,y=center_y-100)
button = Button(text="Quên mật khẩu",borderwidth=3, font=("Times", 16,"bold"),command=forget_password, bg="Red",border=5)
button.place(x=center_x+50,y=center_y-100)
button = Button(text="Thoát", font=("times", 16, "bold"), command=root.destroy, bg="white",border=5)
button.place(x=50,y=50)
root.mainloop()