from tkinter import *
from tkinter import messagebox
import pymysql

def login():
    con=pymysql.connect(host="localhost",user="root",password="",database="preexam")
    cur=con.cursor()
    cur.execute("select * from admin where username=%s and password=%s",
                (username_entry.get(),password_entry.get()))
    if cur.fetchone():
        messagebox.showinfo("Success","Login Successful")
        root.destroy()
        import exam
        exam.main()
    else:
        messagebox.showerror("Error","Invalid username or password")
    con.close() 

def toggle_password():
    if password_entry.cget('show') == "*":
        password_entry.config(show="")
        show_btn.config(text="Hide")
    else:
        password_entry.config(show="*")
        show_btn.config(text="Show")

root = Tk()
root.title("PreExamination System - Login")
root.geometry("1250x690")
root.configure(bg="#1e1e2f")
# root.resizable(False, False)

# Title
Label(root,
      text="PreExamination System",
      font=("Segoe UI", 22, "bold"),
      fg="white",
      bg="#1e1e2f").pack(padx=20,pady=30)

# Login Frame
login_frame = Frame(root, bg="#2c2c3e", bd=0)
login_frame.pack(pady=10)

Label(login_frame,
      text="Admin Login",
      font=("Segoe UI", 16, "bold"),
      fg="white",
      bg="#2c2c3e").grid(row=0, columnspan=2, pady=20)

# Username
Label(login_frame,
      text="Username",
      font=("Segoe UI", 12),
      fg="white",
      bg="#2c2c3e").grid(row=1, column=0, pady=10, padx=10, sticky="w")

username_entry = Entry(login_frame,
                       font=("Segoe UI", 12),
                       width=25)
username_entry.grid(row=1, column=1, pady=10)

# Password
Label(login_frame,
      text="Password",
      font=("Segoe UI", 12),
      fg="white",
      bg="#2c2c3e").grid(row=2, column=0, pady=40, padx=10, sticky="w")

password_entry = Entry(login_frame,
                       font=("Segoe UI", 12),
                       width=25,
                       show="*")
password_entry.grid(row=2, column=1, pady=10)

# Show/Hide Button
show_btn = Button(login_frame,
                  text="Show",
                  command=toggle_password,
                  width=6)
show_btn.grid(row=2, column=2, padx=5)

# Login Button
Button(root,
       text="Login",
       font=("Segoe UI", 12, "bold"),
       bg="#4CAF50",
       fg="white",
       width=20,
       command=login).pack(pady=30)

root.mainloop()