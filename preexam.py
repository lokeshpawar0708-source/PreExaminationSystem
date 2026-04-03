from tkinter import *
from tkinter import ttk, messagebox
import pymysql
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle
from reportlab.lib.styles import getSampleStyleSheet
from reportlab.lib import colors
from reportlab.lib.units import inch
from tkcalendar import DateEntry
import smtplib,ssl
from email.message import EmailMessage
import time

class Teacher:
    def __init__(self, root): 
        self.root = root                                                                                                    
        self.root.title("PREEXAMINATION SYSTEM")
        self.root.geometry("1350x720")
        # self.root.resizable(False, False)

        title = Label(self.root, text="PreExamination System",bd=10,relief=GROOVE,
                      font=("times new roman", 30, "bold"),
                      bg="gray", fg="light blue")
        title.pack(side=TOP, fill=X)

        # ================= VARIABLES =================
        self.UID_no_var = StringVar()
        self.name_var = StringVar()
        self.email_var = StringVar()
        self.contactno_var = StringVar()
        self.subject_var = StringVar()
        self.search_by = StringVar()
        self.search_txt = StringVar()

        self.duty_teacher = StringVar()
        self.duty_subject = StringVar()
        self.duty_date = StringVar()
        self.duty_hall = StringVar()

        # ================= MANAGE TEACHER =================
        Manage_frame = Frame(self.root, bd=10, relief=RIDGE, bg="gray")
        Manage_frame.place(x=10, y=90, width=480, height=580)

        Label(Manage_frame, text="Manage Teacher",
              bg="gray", fg="light blue",
              font=("times new roman", 25, "bold")).grid(row=0, columnspan=2, pady=20)

        labels = ["UID No.", "Name.", "Email.", "Contact No.", "Subject."]
        for i, text in enumerate(labels):
            Label(Manage_frame, text=text, bg="gray", fg="light blue",
                  font=("times new roman", 18, "bold")).grid(row=i+1, column=0, pady=10,sticky="W")

        Entry(Manage_frame, textvariable=self.UID_no_var,
              font=("times new roman", 18), bd=5).grid(row=1, column=1)
        Entry(Manage_frame, textvariable=self.name_var,
              font=("times new roman", 18), bd=5).grid(row=2, column=1)
        Entry(Manage_frame, textvariable=self.email_var,
              font=("times new roman", 18), bd=5).grid(row=3, column=1)

        text_contact=Entry(Manage_frame, textvariable=self.contactno_var,
              font=("times new roman", 18), bd=5)
        text_contact.grid(row=4, column=1)
        text_contact.bind("<KeyPress>",self.only_numbers)
        
        combo_subject = ttk.Combobox(Manage_frame, textvariable=self.subject_var,
                                     state="readonly", font=("times new roman", 18))
        combo_subject['values'] = ("php programming", "python programming",
                                   "computer networking", "operating system",
                                   "cloud computing", "data science")
        combo_subject.grid(row=5, column=1)

        btn_Frame = Frame(Manage_frame, bg="gray")
        btn_Frame.place(x=30, y=420, width=430)

        Button(btn_Frame, text="Add", width=10,
               command=self.add_teacher).grid(row=0, column=0, padx=5)
        Button(btn_Frame, text="Update", width=10,
               command=self.update_data).grid(row=0, column=1, padx=5)
        Button(btn_Frame, text="Delete", width=10,
               command=self.delete_data).grid(row=0, column=2, padx=5)
        Button(btn_Frame, text="Clear", width=10,
               command=self.clear).grid(row=0, column=3, padx=5)

        # ================= RIGHT SECTION =================
        Detail_Frame = Frame(self.root, bd=10, relief=RIDGE, bg="gray")
        Detail_Frame.place(x=500, y=90, width=830, height=580)

        Label(Detail_Frame, text="Search By:",
              bg="gray", fg="light blue",
              font=("times new roman", 15, "bold")).grid(row=0,column=0,pady=20,padx=20,sticky="w")

        combo_search = ttk.Combobox(Detail_Frame,
                                    textvariable=self.search_by,
                                    width=20, state="readonly")
        combo_search['values'] = ("UID_no", "name")
        combo_search.grid(row=0,column=1,pady=10,padx=3)

        Entry(Detail_Frame, textvariable=self.search_txt,
              width=20).grid(row=0,column=2,pady=10,padx=20,sticky="w")

        Button(Detail_Frame, text="Search",width=10,
               command=self.search_data).grid(row=0,column=3,padx=10,pady=10)
        Button(Detail_Frame, text="Show All",width=15,
               command=self.fetch_data).grid(row=0,column=4,padx=10,pady=10)

        # ================= TEACHER TABLE =================
        Table_Frame = Frame(Detail_Frame,bd=4,relief=RIDGE,bg="light blue")
        Table_Frame.place(x=10, y=50, width=800, height=200)
        
        scroll_y = Scrollbar(Table_Frame, orient=VERTICAL)
    
        self.Teacher_table = ttk.Treeview(
            Table_Frame,
            columns=("UID", "Name", "Email", "Contact", "Subject"),
            yscrollcommand=scroll_y.set
        )

        scroll_y.pack(side=RIGHT, fill=Y)
        scroll_y.config(command=self.Teacher_table.yview)

        for col in ("UID", "Name", "Email", "Contact", "Subject"):
            self.Teacher_table.heading(col, text=col)
            self.Teacher_table.column(col, width=163)

        self.Teacher_table['show'] = 'headings'
        self.Teacher_table.pack(fill=BOTH, expand=1)
        self.Teacher_table.bind("<ButtonRelease-1>", self.get_cursor)

        # ================= EXAM DUTY =================
        duty_frame = Frame(Detail_Frame, bd=4, relief=RIDGE, bg="gray")
        duty_frame.place(x=10, y=260, width=800, height=130)

        Label(duty_frame, text="Assign Exam Duty",
              bg="gray",fg="light blue",
              font=("times new roman", 15, "bold")).grid(row=0, columnspan=4)

        Label(duty_frame, text="Teacher.",fg="lightblue",bg="gray",font=("times new roman", 13, "bold")).grid(row=1, column=0,pady=10,padx=10,sticky="w")
        self.teacher_combo = ttk.Combobox(
            duty_frame, textvariable=self.duty_teacher,
            values=self.get_teacher_list(), width=15)
        self.teacher_combo.grid(row=1, column=1)

        Label(duty_frame, text="Subject.",fg="lightblue",bg="gray",font=("times new roman", 13, "bold")).grid(row=1, column=2,pady=10,padx=10,sticky="w")
        Entry(duty_frame, textvariable=self.duty_subject,
              width=15).grid(row=1, column=3)

        Label(duty_frame, text="Date.",fg="lightblue",bg="gray",font=("times new roman", 13, "bold")).grid(row=2, column=0)
        # style=ttk.style()
        # style.theme_use('default')
        self.date_entry=DateEntry(
            duty_frame,
            textvariable=self.duty_date,
            width=12,
            background="darkblue",
            foreground="white",
            borderwidth=2,
            date_pattern='yyyy-mm-dd'
        )
        self.date_entry.grid(row=2,column=1)

        Label(duty_frame, text="Hall.",fg="lightblue",bg="gray",font=("times new roman", 13, "bold")).grid(row=2, column=2)
        Entry(duty_frame, textvariable=self.duty_hall,
              width=15).grid(row=2, column=3)

        # Button(duty_frame, text="Assign Duty",
        #        command=self.assign_duty).grid(column=25,columnspan=4)

        # ================= DUTY TABLE =================
        duty_table_frame = Frame(Detail_Frame,bd=4,relief=RIDGE,bg="light blue")
        duty_table_frame.place(x=10, y=400, width=800, height=150)

        scroll_duty = Scrollbar(duty_table_frame, orient=VERTICAL)

        self.duty_table = ttk.Treeview(
            duty_table_frame,
            columns=("UID", "Name", "Subject", "Date", "Hall"),
            yscrollcommand=scroll_duty.set
        )

        scroll_duty.pack(side=RIGHT, fill=Y)
        scroll_duty.config(command=self.duty_table.yview)

        for col in ("UID", "Name", "Subject", "Date", "Hall"):
            self.duty_table.heading(col, text=col)
            self.duty_table.column(col, width=120)

        self.duty_table['show'] = 'headings'
        self.duty_table.pack(fill=BOTH, expand=1)
        
        Button(Detail_Frame, text="Assign Duty",
               command=self.assign_duty).place(x=430,y=340)
        
        Button(Detail_Frame, text="Export PDF",
               command=self.export_pdf).place(x=540, y=340)
        
        Button(Detail_Frame,text="Delete Duty",
               command=self.delete_duty,fg="white",bg="red").place(x=700,y=340)

        self.fetch_data()
        self.fetch_duty()

    # ================= DATABASE =================

    def connect(self):
        return pymysql.connect(
            host="localhost",
            user="root",
            password="",
            database="preexam"
        )

    def add_teacher(self):
        if (self.UID_no_var.get()=="" or self.name_var.get()==""):
            messagebox.showerror("Error","All fields required")
            return
        try:
            con=self.connect()
            cur=con.cursor()
            cur.execute("insert into teachers values(%s,%s,%s,%s,%s)",
                        (
                        self.UID_no_var.get(),
                        self.name_var.get(),
                        self.email_var.get(),
                        self.contactno_var.get(),
                        self.subject_var.get()
                        )
                    )
            if "@" not in self.email_var.get():
               messagebox.showerror("Error","Invalid Email")
               return 
        
            con.commit()
            self.fetch_data()
            self.clear()
            con.close()
            messagebox.showinfo("success",
                                "Teacher information is added successfully",
                                parent=self.root)   
        except Exception as es:
           messagebox.showerror("Error",f"due to{str(es)}",parent=self.root)

    def send_email(self):
        user_email=self.current_email
        print("Sending email to:", user_email)
        smtp_server="smtp.gmail.com"
        port=587
        sender_email="lokeshpawar0708@gmail.com"
        password="ixnsapohulmuggci"
        context=ssl.create_default_context()
        server=smtplib.SMTP(smtp_server,port)
        server.ehlo()  
        try:
            server.starttls(context=context)
            server.ehlo()
            server.login(sender_email,password)
            print("Login Successfull")
            
            subject="Exam Duty Assigned"
            
            message=f"""Subject: {subject}

            Hello,

            Your exam duty has been assigned.

            Subject: {self.subject_var.get()}
            Date: {self.duty_date.get()}
            Hall: {self.duty_hall.get()}
            
            Pre Examination Syatem
            """
            
            print("Sending email to:",user_email)
            server.sendmail(sender_email,user_email,message)
            print("Email sent successfully")
            
        except Exception as es:
            messagebox.showerror("Error",f"due to{str(es)}",parent=self.root)
        finally:
            server.quit()    
     
    def only_numbers(self,event):
        if event.char.isdigit() or event.keysym=="BackSpace":
            return 
        else:
            return "break"

    def fetch_data(self):
        con = self.connect()
        cur = con.cursor()
        cur.execute("SELECT * FROM teachers")
        rows = cur.fetchall()
        # if len(rows)!=0:
        self.Teacher_table.delete(*self.Teacher_table.get_children())
        for row in rows:
               self.Teacher_table.insert('', END, values=row)
        # con.commit()   
        con.close()

    def fetch_duty(self):
        con = self.connect()
        cur = con.cursor()
        cur.execute("SELECT teacher_uid,name,subject,exam_date,hall_no FROM duty")
        rows = cur.fetchall()
        self.duty_table.delete(*self.duty_table.get_children())
        for row in rows:
            self.duty_table.insert('', END, values=row)
        con.close()

    def get_cursor(self, event):
        cursor_row = self.Teacher_table.focus()
        contents = self.Teacher_table.item(cursor_row)
        row = contents['values']
        if row:
            self.UID_no_var.set(row[0])
            self.name_var.set(row[1])
            self.email_var.set(row[2])
            self.contactno_var.set(row[3])
            self.subject_var.set(row[4])

    def update_data(self):
        if (self.UID_no_var.get()=="" or self.name_var.get()==""):
            messagebox.showerror("error","all fields required")
            return
        try:
            update=messagebox.askyesno("Update","Are you sure update data",parent=self.root)
            if not update:
                return
            con = self.connect()
            cur = con.cursor()
            cur.execute("""UPDATE teachers SET name=%s,email=%s,
                    contactno=%s,subject=%s WHERE UID_no=%s""",
                    (self.name_var.get(),
                     self.email_var.get(),
                     self.contactno_var.get(),
                     self.subject_var.get(),
                     self.UID_no_var.get()))
            con.commit()
            self.fetch_data()
            self.clear()
            con.close()
            messagebox.showinfo("success","teachers data update successfully",parent=self.root)
        except Exception as es:
            messagebox.showerror("Error",f"due to{str(es)}",parent=self.root)

    def delete_data(self):
        if self.UID_no_var.get()=="":
            messagebox.showerror("Error","all fields are required",parent=self.root)
            return
        try:
            delete=messagebox.askyesno("Delete","Are you sure the delete this data")
            if not delete:
                return
            con = self.connect()
            cur = con.cursor()
            sql="delete from teachers where UID_no=%s"
            value=(self.UID_no_var.get(),)
            cur.execute(sql,value)

            con.commit()
            self.fetch_data()
            self.clear()
            con.close
            messagebox.showinfo("Delete","your data has been deleted",parent=self.root)
        except Exception as es:
            messagebox.showerror("Error",f"due to{str(es)}",parent=self.root)    

    def delete_duty(self):
        selected=self.duty_table.focus()
        data=self.duty_table.item(selected,"values")

        if selected == "":
            messagebox.showerror("Error","Select a duty record first")
            return
        uid= data[0]
        date= data[3]
        
        try:  
            delete=messagebox.askyesno("Delete","Are you sure the delete this data")
            if not delete:
                return
            con=self.connect()
            cur=con.cursor()
            cur.execute("delete from duty where teacher_uid=%s AND exam_date=%s",(uid,date))
            con.commit()
            con.close()
            self.fetch_duty()
            messagebox.showinfo("Delete","your data has been deleted",parent=self.root)
        except Exception as es:
            messagebox.showerror("Error",f"due to{str(es)}",parent=self.root)           

    def clear(self):
        self.UID_no_var.set("")
        self.name_var.set("")
        self.email_var.set("")
        self.contactno_var.set("")
        self.subject_var.set("")

    def search_data(self):
        con = self.connect()
        cur = con.cursor()
        query = "SELECT * FROM teachers WHERE " + \
            self.search_by.get() + " LIKE %s"
        cur.execute(query, ('%' + self.search_txt.get() + '%',))
        rows = cur.fetchall()
        self.Teacher_table.delete(*self.Teacher_table.get_children())
        for row in rows:
            self.Teacher_table.insert('', END, values=row)
        con.close()

    # ================= DUTY =================

    def get_teacher_list(self):
        con = self.connect()
        cur = con.cursor()
        cur.execute("SELECT UID_no FROM teachers")
        rows = cur.fetchall()
        con.close()
        return [row[0] for row in rows]

    def assign_duty(self):
        con = self.connect()
        cur = con.cursor()

        cur.execute("SELECT * FROM duty WHERE teacher_uid=%s AND exam_date=%s",
                    (self.duty_teacher.get(),
                     self.duty_date.get()))
        if cur.fetchone():
            messagebox.showerror(
                "Error", "Teacher already assigned on this date")
            con.close()
            return

        cur.execute("SELECT name,email FROM teachers WHERE UID_no=%s",
                    (self.duty_teacher.get(),))
        result = cur.fetchone()

        if result is None:
            messagebox.showerror("Error","Teacher not found")
            con.close()
            return
        name = result[0]
        email=result[1]

        cur.execute("""INSERT INTO duty
                    (teacher_uid,name,subject,exam_date,hall_no)
                    VALUES (%s,%s,%s,%s,%s)""",
                    (self.duty_teacher.get(),
                     name,
                     self.duty_subject.get(),
                     self.duty_date.get(),
                     self.duty_hall.get()))
        con.commit()
        self.current_email=email
        self.send_email()
        con.close()
        self.fetch_duty()
        

    # ================= PDF =================

    def export_pdf(self):
        doc = SimpleDocTemplate("Exam_Duty_Report.pdf")
        elements = []
        styles = getSampleStyleSheet()

        elements.append(
            Paragraph("PreExamination System", styles['Title']))
        elements.append(Spacer(1, 0.3 * inch))
        elements.append(
            Paragraph("Exam Duty Report", styles['Heading2']))
        elements.append(Spacer(1, 0.3 * inch))

        data = [["UID", "Name", "Subject", "Date", "Hall"]]
        for row in self.duty_table.get_children():
            data.append(self.duty_table.item(row)['values'])

        table = Table(data)
        table.setStyle(TableStyle([
            ('BACKGROUND', (0, 0), (-1, 0), colors.grey),
            ('GRID', (0, 0), (-1, -1), 1, colors.black)
        ]))

        elements.append(table)
        doc.build(elements)

        messagebox.showinfo("Success", "PDF Generated Successfully")

def main():
    root=Tk()
    obj=Teacher(root)
    root.mainloop()

# def main(parent):
#     new_window=Toplevel(parent)
#     obj=Teacher(new_window)
    

if __name__ == "__main__":
    main()
