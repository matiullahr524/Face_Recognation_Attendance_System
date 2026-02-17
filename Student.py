from tkinter import *
from tkinter import ttk
from PIL import Image,ImageTk
from tkinter import messagebox
import mysql.connector


 



class Student:
    def __init__(self,root):
        self.root=root
        self.root.geometry("1530x790+0+0")
        self.root.title("Student Registration")

        # =================variables==============
        # ("Dep","Course","year","sem","ID","name","div","Roll_no","Gender","DOB","Add","Email","Teacher","photo")
        self.var_name=StringVar()
        self.var_Student_Father_name=StringVar()
        self.var_dep=StringVar()
        self.var_Course=StringVar()
        self.var_year=StringVar()
        self.var_sem=StringVar()
        self.var_div=StringVar()
        self.var_Roll_no=StringVar()
        self.var_Gender=StringVar()
        self.var_DOB=StringVar()
        self.var_add=StringVar()
        self.var_Email=StringVar()
        self.var_Teacher=StringVar()
        self.var_photo=StringVar()
        self.var_Phone_number=StringVar()
        

        
        # First image
        img1=Image.open(r"C:\Users\Mtiullah Sabiri\Desktop\project folder\python code files\new images\top.jpg")
        img1=img1.resize((1530,130),Image.Resampling.LANCZOS)
        self.photoimg1=ImageTk.PhotoImage(img1)

        f_lbl=Label(self.root,image=self.photoimg1)
        f_lbl.place(x=0,y=0,width=1530,height=130)


        # Background image
        img12=Image.open(r"C:\Users\Mtiullah Sabiri\Desktop\project folder\python code files\new images\bg.jpg") 
        img12=img12.resize((1530,710),Image.Resampling.LANCZOS)
        self.photoimg12=ImageTk.PhotoImage(img12)

        B_img=Label(self.root,image=self.photoimg12)
        B_img.place(x=0,y=130,width=1530,height=710)

        # Software label 
        title_lbl=Label(B_img,text="دزده کونکو د ثبتولو پاڼه  "
        ,font=("Bahij zar",30,"bold"),bg="white",fg="black")
        title_lbl.place(x=0,y=-6,width=1530,height=50)
        
        main_frame=Frame(B_img,bd=2, bg="white")
        main_frame.place(x=0,y=50,width=1530,height=659) 

        # left Label frame
        Left_frame=LabelFrame(main_frame,bd=2,bg="white",relief=RIDGE,text="Student Details", font=("times new roman",12,"bold"))
        Left_frame.place(x=10,y=10,width=800,height=580 )

        Left_image=Image.open(r"C:\Users\Mtiullah Sabiri\Desktop\project folder\python code files\new images\Student.jpg")
        Left_image=Left_image.resize((220,150),Image.Resampling.LANCZOS)
        self.photoLeft_imag=ImageTk.PhotoImage(Left_image)

        f_lbl=Label(Left_frame,image=self.photoLeft_imag)
        f_lbl.place(x=560,y=0,width=220,height=150)

        # Current Coures
        Current_frame=LabelFrame(Left_frame,bd=2,bg="white",relief=RIDGE,text="داوسني کورسونو معلومات ثبتولو برخه", font=("Bahij zar",12,"bold"))
        Current_frame.place(x=5,y=148,width=790,height=115 )

        # Department label
        dep_label=Label(Current_frame,text="Department",font=("times new roman",12,"bold"),bg="white") 
        dep_label.grid(row=0,column=0,padx=5,pady=12,sticky=W)

        dep_combo=ttk.Combobox(Current_frame,textvariable=self.var_dep,font=("times new roman",10,),width=20,state="readonly")
        dep_combo["values"]=("Slecet department","computer","network engineer","IT Officer","Mechanical")
        dep_combo.current(0)
        dep_combo.grid(row=0,column=1,padx=5,pady=12,sticky=W)

        # Course label
        dep_label=Label(Current_frame,text="Course",font=("times new roman",12,"bold"),bg="white") 
        dep_label.grid(row=0,column=2,padx=5,pady=12,sticky=W)

        dep_combo=ttk.Combobox(Current_frame,textvariable=self.var_Course,font=("times new roman",10,),width=20,state="readonly")
        dep_combo["values"]=("Slecet course","MS-Office","Hardware","Software","designing","video-editing",
        "CCNA","CCNP","internet","IT","IS","Database")
        dep_combo.current(0)
        dep_combo.grid(row=0,column=3,padx=5,pady=12,sticky=W)

        # Year label
        dep_label=Label(Current_frame,text="Year",font=("times new roman",12,"bold"),bg="white") 
        dep_label.grid(row=1,column=0,padx=5,pady=12,sticky=W)

        dep_combo=ttk.Combobox(Current_frame,textvariable=self.var_year,font=("times new roman",10,),width=20,state="readonly")
        dep_combo["values"]=("Slecet year","2020-21","2021-22","2022-23","2023-24","2024-25","2025-26","2026-27","2027-28","2028-29","2029-30")
        dep_combo.current(0)
        dep_combo.grid(row=1,column=1,padx=5,pady=12,sticky=W)

        # Semester label
        dep_label=Label(Current_frame,text="Semester",font=("Times new roman",12,"bold"),bg="white") 
        dep_label.grid(row=1,column=2,padx=5,pady=12,sticky=W)

        dep_combo=ttk.Combobox(Current_frame,textvariable=self.var_sem,font=("times new roman",10,),width=20,state="readonly")
        dep_combo["values"]=("Slecet Semester","First","second","third","fourth","fifth","sixth","seventh","eighth")
        dep_combo.current(0)
        dep_combo.grid(row=1,column=3,padx=5,pady=12,sticky=W)

        # Class Student information
        Class_Student_frame=LabelFrame(Left_frame,bd=2,bg="white",relief=RIDGE,text="Class Student information", font=("times new roman",12,"bold"))
        Class_Student_frame.place(x=5,y=265,width=790,height=290 )

        # Student Name
        name_label=Label(Class_Student_frame,text="Student Name",font=("Times new roman",11,"bold"),bg="white") 
        name_label.grid(row=0,column=2,padx=5,pady=5,sticky=W)

        name_entry=ttk.Entry(Class_Student_frame,textvariable=self.var_name,width=20,font=("Times new roman",11,"bold"))
        name_entry.grid(row=0,column=3,padx=10,pady=5,sticky=W,)
        # Student F/Name 
        Student_Father_name_label=Label(Class_Student_frame,text="Student F/Name",font=("Times new roman",11,"bold"),bg="white") 
        Student_Father_name_label.grid(row=0,column=0,padx=5,pady=5,sticky=W)

        Student_Father_name_entry=ttk.Entry(Class_Student_frame,textvariable=self.var_Student_Father_name,width=20,font=("Times new roman",11,"bold"))
        Student_Father_name_entry.grid(row=0,column=1,padx=5,pady=5,sticky=W,)

        

        # Roll no  
        roll_no_label=Label(Class_Student_frame,text=" Roll No",font=("Times new roman",11,"bold"),bg="white") 
        roll_no_label.grid(row=1,column=0,padx=5,pady=5,sticky=W)
        
        roll_no_entry=ttk.Entry(Class_Student_frame,textvariable=self.var_Roll_no,width=20,font=("Times new roman",11,"bold"))
        roll_no_entry.grid(row=1,column=1,padx=10,pady=5,sticky=W,)

        # Gender  
        Gender_label=Label(Class_Student_frame,text="Gender",font=("Times new roman",11,"bold"),bg="white") 
        Gender_label.grid(row=1,column=2,padx=5,pady=5,sticky=W)
    
        Gender_entry=ttk.Entry(Class_Student_frame,textvariable=self.var_Gender,width=20,font=("Times new roman",11,"bold"))
        Gender_entry.grid(row=1,column=3,padx=10,pady=5,sticky=W,)


        # Email 
        Email_label=Label(Class_Student_frame,text="Email",font=("Times new roman",11,"bold"),bg="white") 
        Email_label.grid(row=2,column=0,padx=5,pady=5,sticky=W)
        
        Email_entry=ttk.Entry(Class_Student_frame,textvariable=self.var_Email,width=20,font=("Times new roman",11,"bold"))
        Email_entry.grid(row=2,column=1,padx=10,pady=5,sticky=W,)

        # Phone Number   
        Phone_Number_label=Label(Class_Student_frame,text="Phone number",font=("Times new roman",11,"bold"),bg="white") 
        Phone_Number_label.grid(row=2,column=2,padx=5,pady=5,sticky=W)
        
        Phone_Number_entry=ttk.Entry(Class_Student_frame,textvariable=self.var_Phone_number,width=20,font=("Times new roman",11,"bold"))
        Phone_Number_entry.grid(row=2,column=3,padx=10,pady=5,sticky=W,)


        # Teacher Name   
        Teacher_Name_label=Label(Class_Student_frame,text="Teacher",font=("Times new roman",11,"bold"),bg="white") 
        Teacher_Name_label.grid(row=3,column=0,padx=5,pady=5,sticky=W)
        
        Teacher_Name_entry=ttk.Entry(Class_Student_frame,textvariable=self.var_Teacher,width=20,font=("Times new roman",11,"bold"))
        Teacher_Name_entry.grid(row=3,column=1,padx=10,pady=5,sticky=W,)

        # Class Division 
        Class_Division_label=Label(Class_Student_frame,text="Class Division",font=("Times new roman",11,"bold"),bg="white") 
        Class_Division_label.grid(row=3,column=2,padx=5,pady=5,sticky=W)
        
        Class_Division_entry=ttk.Entry(Class_Student_frame,textvariable=self.var_div,width=20,font=("Times new roman",11,"bold"))
        Class_Division_entry.grid(row=3,column=3,padx=10,pady=5,sticky=W,)

        # Address 
        Address_label=Label(Class_Student_frame,text="Address",font=("Times new roman",11,"bold"),bg="white") 
        Address_label.grid(row=4,column=0,padx=5,pady=5,sticky=W)
        Address_entry=ttk.Entry(Class_Student_frame,textvariable=self.var_add,width=20,font=("Times new roman",11,"bold"))
        Address_entry.grid(row=4,column=1,padx=10,pady=5,sticky=W,)

        # Date Of birth  
        Date_Of_Birth_label=Label(Class_Student_frame,text="DOB",font=("Times new roman",11,"bold"),bg="white") 
        Date_Of_Birth_label.grid(row=4,column=2,padx=5,pady=5,sticky=W)       
        Date_Of_Birth_entry=ttk.Entry(Class_Student_frame,textvariable=self.var_DOB,width=20,font=("Times new roman",11,"bold"))
        Date_Of_Birth_entry.grid(row=4,column=3,padx=10,pady=5,sticky=W,)

        # radio button
        self.var_radio1=StringVar()
        Radionbtn1=ttk.Radiobutton(Class_Student_frame,variable=self.var_radio1,text="Take a photo Sample",value="Yes")
        Radionbtn1.grid(row=6,column=0)

        Radionbtn1=ttk.Radiobutton(Class_Student_frame,variable=self.var_radio1,text="No a photo Sample",value="No")
        Radionbtn1.grid(row=6,column=1)
        
        # bbutton frame
        btn_frame=Frame(Class_Student_frame,bd=2,relief=RIDGE,bg="white")
        btn_frame.place(x=0,y=200,width=785,height=68)

        # save_btn
        save_btn=Button(btn_frame,command=self.add_data,text="save",font=("Times new roman",11,"bold"),bg="light gray",fg="black",width=21,bd=1)
        save_btn.grid(row=0,column=0)
        # updata_btn
        updata_btn=Button(btn_frame,text="Updata",font=("Times new roman",11,"bold"),bg="light gray",fg="black",width=21,bd=1)
        updata_btn.grid(row=0,column=1)
        # Delete_btn
        Delete_btn=Button(btn_frame,text="Delete",font=("Times new roman",11,"bold"),bg="light gray",fg="black",width=20,bd=1)
        Delete_btn.grid(row=0,column=2)
        # Reset_btn
        Reset_btn=Button(btn_frame,text="Reset",font=("Times new roman",11,"bold"),bg="light gray",fg="black",width=21,bd=1)
        Reset_btn.grid(row=0,column=3)

        # Take photo and updata photo button frame
        btn_frame1=Frame(Class_Student_frame,bd=2,relief=RIDGE,bg="white")
        btn_frame1.place(x=0,y=233,width=785,height=35)

        # Take_phone_btn
        Take_photo_btn=Button(btn_frame1,text="Take photo sample",font=("Times new roman",11,"bold"),bg="light gray",fg="black",width=43,bd=1)
        Take_photo_btn.grid(row=0,column=0)

        # update_phone_sample_btn
        Take_photo_btn=Button(btn_frame1,text="Update photo sample",font=("Times new roman",11,"bold"),bg="light gray",fg="black",width=42,bd=1)
        Take_photo_btn.grid(row=0,column=1)

        # Right Label frame
        Right_frame=LabelFrame(main_frame,bd=2,bg="white",relief=RIDGE,text="Search Students ", font=("times new roman",12,"bold"))
        Right_frame.place(x=820,y=10,width=690,height=580)
    
        Right_image=Image.open(r"C:\Users\Mtiullah Sabiri\Desktop\project folder\python code files\new images\Student.jpg")
        Right_image=Right_image.resize((220,150),Image.Resampling.LANCZOS)
        self.photoRight_imag=ImageTk.PhotoImage(Right_image)

        f_lbl=Label(Right_frame,image=self.photoRight_imag)
        f_lbl.place(x=450,y=0,width=220,height=150)

        # ======== Search system ===============
        Search_frame=LabelFrame(Right_frame,bd=2,bg="white",relief=RIDGE,text="Search System", font=("times new roman",12,"bold"))
        Search_frame.place(x=5,y=147,width=677,height=70 )

        #search buttom label
        Search_label=Label(Search_frame,text="Search by:",font=("Times new roman",11,"bold"),bg="light gray",width=10) 
        Search_label.grid(row=0,column=0,padx=5,sticky=W)

        Search_combo=ttk.Combobox(Search_frame,font=("times new roman",10,),width=20,state="readonly")
        Search_combo["values"]=("Slecet","Roll_No","phone_No")
        Search_combo.current(0)
        Search_combo.grid(row=0,column=1,padx=5,pady=12,sticky=W)

        Search_entry=ttk.Entry(Search_frame,width=20,font=("Times new roman",11,"bold"))
        Search_entry.grid(row=0,column=2,padx=10,pady=5,sticky=W,)

        # Search_btn
        Search_btn=Button(Search_frame,text="Search",font=("Times new roman",11,"bold"),bg="light gray",fg="black",width=10,bd=1)
        Search_btn.grid(row=0,column=3)
        # Show_all_btn
        Show_all_btn=Button(Search_frame,command=self.add_data,text="Show all",font=("Times new roman",11,"bold"),bg="light gray",fg="black",width=10,bd=1)
        Show_all_btn.grid(row=0,column=4,padx=6)

        # ========table========
        Table_frame=Frame(Right_frame,bd=2,bg="white",relief=RIDGE)
        Table_frame.place(x=5,y=220,width=677,height=330)
        # --------------------------scroll button--------------------------------------------------
        Scroll_x=ttk.Scrollbar(Table_frame,orient=HORIZONTAL)
        Scroll_y=ttk.Scrollbar(Table_frame,orient=VERTICAL)

        self.Student_table=ttk.Treeview(Table_frame,column=("STD_ID","Std_name","Std_F/name","Dep","Course","year","sem","div","Roll_no","Gender","DOB","Add","Email","phone_number","Teacher","photo"),
        xscrollcommand=Scroll_x.set,yscrollcommand=Scroll_y.set)

        Scroll_x.pack(side=BOTTOM,fill=X)
        Scroll_y.pack(side=RIGHT,fill=Y)

        Scroll_x.config(command=self.Student_table.xview)
        Scroll_y.config(command=self.Student_table.yview)


        self.Student_table.heading("STD_ID", text="ID")
        self.Student_table.heading("Std_name", text="NAME")
        self.Student_table.heading("Std_F/name", text="NAME")
        self.Student_table.heading("Dep",text="Department")
        self.Student_table.heading("Course", text="COURSE")
        self.Student_table.heading("year", text="YEAR")
        self.Student_table.heading("sem", text="SEMESTER")
        self.Student_table.heading("div", text="DIVISION")
        self.Student_table.heading("Roll_no", text="Roll_no")
        self.Student_table.heading("Gender", text="Gender")
        self.Student_table.heading("DOB", text="DOB")
        self.Student_table.heading("Add", text="ADDRESS")
        self.Student_table.heading("Email", text="E_address")
        self.Student_table.heading("phone_number", text="Phone_number")
        self.Student_table.heading("Teacher", text="Teacher")
        self.Student_table.heading("photo", text="Photo_Status")
        self.Student_table["show"]="headings"

        self.Student_table.column("STD_ID", width=100)
        self.Student_table.column("Std_name", width=100)
        self.Student_table.column("Std_F/name", width=100)
        self.Student_table.column("Dep", width=100)
        self.Student_table.column("Course", width=100)
        self.Student_table.column("year", width=100)
        self.Student_table.column("sem", width=100)
        self.Student_table.column("div", width=100)
        self.Student_table.column("Roll_no", width=100)
        self.Student_table.column("Gender", width=100)
        self.Student_table.column("DOB", width=100)
        self.Student_table.column("Add", width=100)
        self.Student_table.column("Email", width=100)
        self.Student_table.column("Teacher", width=100)
        self.Student_table.column("phone_number", width=100)
        self.Student_table.column("photo", width=100)

        self.Student_table.pack(fill=BOTH,expand=1)
        self.Fetch_data()

        # ====================function declaration===================

    def add_data(self):
    
     if self.var_dep.get() == "Select Department" or \
       self.var_Course.get() == "" or \
       self.var_year.get() == "" or \
       self.var_sem.get() == "" or \
       self.var_std_name.get() == "" or \
       self.var_div.get() == "" or \
       self.var_Roll_no.get() == "" or \
       self.var_Gender.get() == "" or \
       self.var_DOB.get() == "" or \
       self.var_Email.get() == "" or \
       self.var_Phone_number.get() == "" or \
       self.var_add.get() == "" or \
       self.var_Teacher.get() == "" or \
       self.var_radio1.get() == "" or \
       self.var_std_name.get() == "" :
        
        messagebox.showerror("Error", "All fields are required", parent=self.root)

     else:
        try:
            import mysql.connector

            # ✅ CONNECT DATABASE
            mydb = mysql.connector.connect(
                host="localhost",
                user="root",
                password="root",
                database="face_recognizer"
            )

            my_cursor = mydb.cursor()

            # ✅ INSERT QUERY
            query = """
            INSERT INTO student
            (name,Student_Father_name,dep, course, year, semester, division,
             roll, gender, dob, email, phone, address, teacher, photo)
            VALUES (%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s)
            """

            values = (
                self.var_std_name.get(),
                self.var_Student_Father_name(),
                self.var_dep.get(),
                self.var_Course.get(),
                self.var_year.get(),
                self.var_sem.get(),
                self.var_div.get(),
                self.var_Roll_no.get(),
                self.var_Gender.get(),
                self.var_DOB.get(),
                self.var_Email.get(),
                self.var_Phone_number.get(),
                self.var_add.get(),
                self.var_Teacher.get(),
                self.var_radio1.get()
            )

            my_cursor.execute(query, values)
            mydb.commit()
            self.Fetch_data()
            mydb.close()

            messagebox.showinfo("Success", "Student record inserted successfully", parent=self.root)

        except Exception as es:
            messagebox.showerror("Database Error", f"Due To : {str(es)}", parent=self.root)

# ======================fetch data=====================
    
    def Fetch_data(self):
        mydb = mysql.connector.connect(
                host="localhost",
                user="root",
                password="root",
                database="face_recognizer"
            )

        my_cursor = mydb.cursor() 
        query = """
            select * from Student
            """
        my_cursor.execute(query)
        data=my_cursor.fetchall()

        if len(data)!=0:
            self.Student_table.delete(*self.Student_table.get_children())
            for i in data:
                self.Student_table.insert("",END,values=i)
            mydb.commit()
            mydb.close()
        



if __name__ == "__main__":
          root=Tk()
          obj = Student(root)
          root.mainloop()