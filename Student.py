from tkinter import *
from tkinter import ttk
from tkinter import filedialog
from PIL import Image,ImageTk
from tkinter import messagebox
import mysql.connector
import cv2




 



class Student:
    def __init__(self,root):
        self.root=root
        self.root.geometry("1530x790+0+0")
        self.root.title("Student Registration")

        # =================variables==============
        # ("Dep","Course","year","sem","ID","name","div","Roll_no","Gender","DOB","Add","Email","Teacher","photo")
        # self.var_student_id=StringVar()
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
        Left_frame=LabelFrame(main_frame,bd=2,bg="white",relief=RIDGE,text="دزده کونکي معلومات", font=("Bahij zar",12,"bold"))
        Left_frame.place(x=10,y=10,width=800,height=580 )

        # Left_image=Image.open(r"C:\Users\Mtiullah Sabiri\Desktop\project folder\python code files\new images\Student.jpg")
        # Left_image=Left_image.resize((220,150),Image.Resampling.LANCZOS)
        # self.photoLeft_imag=ImageTk.PhotoImage(Left_image)

        img_frame = LabelFrame(
        Left_frame,
        text="Student Image",
        font=("times new roman",12,"bold")
        )
        img_frame.place(x=580,y=0,width=200,height=220)

        self.lbl_student_img = Label(img_frame)
        self.lbl_student_img.place(x=10,y=0,width=180,height=180)

        btn_upload = Button(
            Left_frame,
            text="Upload Image",
            command=self.upload_image
        )

        btn_upload.place(width=200,height=30,x=579,y=223)

        # f_lbl=Label(Left_frame,image=self.photoLeft_imag)
        # f_lbl.place(x=560,y=0,width=220,height=150)
# =============================================================first frame==============================================================================
        # Current Coures frame
        Current_frame=LabelFrame(Left_frame,bd=2,bg="white",relief=RIDGE,text="داوسني کورسونو معلومات ثبتولو برخه", font=("Bahij zar",12,"bold"))
        Current_frame.place(x=5,y=165,width=520,height=130 )

        # Department label
        dep_label=Label(Current_frame,text="څانګه",font=("Bahij zar",12,"bold"),bg="white") 
        dep_label.grid(row=0,column=1,padx=5,pady=8,sticky=W)

        dep_combo=ttk.Combobox(Current_frame,textvariable=self.var_dep,font=("times new roman",10,),width=20,state="readonly")
        dep_combo["values"]=("څانګه انتخاب کړئ","computer","network engineer","IT Officer","Mechanical")
        dep_combo.current(0)
        dep_combo.grid(row=0,column=2,padx=5,pady=8,sticky=W)

        # Year label
        dep_label=Label(Current_frame,text="کال ",font=("‌Bahij zar",12,"bold"),bg="white") 
        dep_label.grid(row=1,column=1,padx=5,pady=3,sticky=W)

        dep_combo=ttk.Combobox(Current_frame,textvariable=self.var_year,font=("times new roman",10,),width=20,state="readonly")
        dep_combo["values"]=("Slecet year","2020-21","2021-22","2022-23","2023-24","2024-25","2025-26","2026-27","2027-28","2028-29","2029-30")
        dep_combo.current(0)
        dep_combo.grid(row=1,column=2,padx=5,pady=3,sticky=W)

        # Course label
        dep_label=Label(Current_frame,text="رشته",font=("‌Bahij zar",12,"bold"),bg="white") 
        dep_label.grid(row=0,column=3,padx=5,pady=8,sticky=W)

        dep_combo=ttk.Combobox(Current_frame,textvariable=self.var_Course,font=("times new roman",10,),width=20,state="readonly")
        dep_combo["values"]=("Slecet course","MS-Office","Hardware","Software","designing","video-editing","CCNA","CCNP","internet","IT","IS","Database")
        dep_combo.current(0)
        dep_combo.grid(row=0,column=4,padx=5,pady=8,sticky=W)

        # Semester label
        dep_label=Label(Current_frame,text="سمیسټر ",font=("Bahij zar",12,"bold"),bg="white") 
        dep_label.grid(row=1,column=3,padx=5,pady=0,sticky=W)

        dep_combo=ttk.Combobox(Current_frame,textvariable=self.var_sem,font=("times new roman",10,),width=20,state="readonly")
        dep_combo["values"]=("Slecet Semester","First","second","third","fourth","fifth","sixth","seventh","eighth")
        dep_combo.current(0)
        dep_combo.grid(row=1,column=4,padx=5,pady=0,sticky=W)


        # ==========================================================================Entery Field and Labels =========================================================================

        # Class Student information
        Class_Student_frame=LabelFrame(Left_frame,bd=2,bg="white",relief=RIDGE,text="دزده کونکي اوسني معلومات", font=("Bahij zar",12,"bold"))
        Class_Student_frame.place(x=5,y=265,width=790,height=290 )

        # Student Name
        name_label=Label(Class_Student_frame,text="دزده کونکي نوم",font=("Bahij zar",11,"bold"),bg="white") 
        name_label.grid(row=0,column=5,padx=5,pady=5,sticky=W)

        name_entry=ttk.Entry(Class_Student_frame,textvariable=self.var_name,width=20,font=("Times new roman",11,"bold"))
        name_entry.grid(row=0,column=4,padx=10,pady=5,sticky=W,)

        # Student F/Name 
        Student_Father_name_label=Label(Class_Student_frame,text="دپلارنوم",font=("Times new roman",11,"bold"),bg="white") 
        Student_Father_name_label.grid(row=0,column=2,padx=10,pady=5,sticky=W)

        Student_Father_name_entry=ttk.Entry(Class_Student_frame,textvariable=self.var_Student_Father_name,width=20,font=("Times new roman",11,"bold"))
        Student_Father_name_entry.grid(row=0,column=1,padx=10,pady=5,sticky=W,)

        # Gender  
        Gender_label=Label(Class_Student_frame,text="جنسیت",font=("Times new roman",11,"bold"),bg="white") 
        Gender_label.grid(row=1,column=5,padx=40,pady=5,sticky=W)

        Gender_combo=ttk.Combobox(Class_Student_frame,textvariable=self.var_Gender,font=("times new roman",10,),width=24,state="readonly")
        Gender_combo["values"]=("Male","Female","Other")
        Gender_combo.current(0)
        Gender_combo.grid(row=1,column=4,padx=10,pady=5,sticky=W)

        # Email 
        Email_label=Label(Class_Student_frame,text="بریښنالیک",font=("Times new roman",11,"bold"),bg="white") 
        Email_label.grid(row=2,column=2,padx=5,pady=5,sticky=W)
        
        Email_entry=ttk.Entry(Class_Student_frame,textvariable=self.var_Email,width=20,font=("Times new roman",11,"bold"))
        Email_entry.grid(row=2,column=1,padx=10,pady=5,sticky=W,)

        # Phone Number   
        Phone_Number_label=Label(Class_Student_frame,text="دتماس شمیره",font=("Times new roman",11,"bold"),bg="white") 
        Phone_Number_label.grid(row=2,column=5,padx=40,pady=5,sticky=W)
        
        Phone_Number_entry=ttk.Entry(Class_Student_frame,textvariable=self.var_Phone_number,width=20,font=("Times new roman",11,"bold"))
        Phone_Number_entry.grid(row=2,column=4,padx=10,pady=5,sticky=W,)


        # Teacher Name   
        Teacher_Name_label=Label(Class_Student_frame,text="استاد نوم ",font=("Times new roman",11,"bold"),bg="white") 
        Teacher_Name_label.grid(row=3,column=2,padx=5,pady=5,sticky=W)
        
        Teacher_Name_entry=ttk.Entry(Class_Student_frame,textvariable=self.var_Teacher,width=20,font=("Times new roman",11,"bold"))
        Teacher_Name_entry.grid(row=3,column=1,padx=10,pady=5,sticky=W,)

        # Class Division 
        Class_Division_label=Label(Class_Student_frame,text="صنف ",font=("Times new roman",12,"bold"),bg="white") 
        Class_Division_label.grid(row=1,column=2,padx=5,pady=5,sticky=W)
        
        Class_Division_entry=ttk.Entry(Class_Student_frame,textvariable=self.var_div,width=20,font=("Times new roman",11,"bold"))
        Class_Division_entry.grid(row=1,column=1,padx=10,pady=5,sticky=W,)

        # Roll no  
        roll_no_label=Label(Class_Student_frame,text="د ثبت ګڼه ",font=("Times new roman",11,"bold"),bg="white") 
        roll_no_label.grid(row=3,column=5,padx=40,pady=5,sticky=W)
        
        roll_no_entry=ttk.Entry(Class_Student_frame,textvariable=self.var_Roll_no,width=20,font=("Times new roman",11,"bold"))
        roll_no_entry.grid(row=3,column=4,padx=10,pady=5,sticky=W,)

        # Address 
        Address_label=Label(Class_Student_frame,text="پته",font=("Times new roman",11,"bold"),bg="white") 
        Address_label.grid(row=4,column=2,padx=5,pady=5,sticky=W)

        Address_entry=ttk.Entry(Class_Student_frame,textvariable=self.var_add,width=20,font=("Times new roman",11,"bold"))
        Address_entry.grid(row=4,column=1,padx=10,pady=5,sticky=W,)

        # Date Of birth  
        Date_Of_Birth_label=Label(Class_Student_frame,text="د زیږیدو کال ",font=("Times new roman",11,"bold"),bg="white") 
        Date_Of_Birth_label.grid(row=4,column=5,padx=40,pady=5,sticky=W) 

        Date_Of_Birth_entry=ttk.Entry(Class_Student_frame,textvariable=self.var_DOB,width=20,font=("Times new roman",11,"bold"))
        Date_Of_Birth_entry.grid(row=4,column=4,padx=10,pady=5,sticky=W,)

        # radio button
        self.var_radio1=StringVar()
        Radionbtn1=ttk.Radiobutton(Class_Student_frame,variable=self.var_radio1,text="عکس اخیستل",value="Yes")
        Radionbtn1.grid(row=6,column=3)

        Radionbtn1=ttk.Radiobutton(Class_Student_frame,variable=self.var_radio1,text="عکس نه اخیستل ",value="No")
        Radionbtn1.grid(row=6,column=1)
        
        # bbutton frame
        btn_frame=Frame(Class_Student_frame,bd=2,relief=RIDGE,bg="white")
        btn_frame.place(x=0,y=200,width=785,height=68)

        # save_btn
        save_btn=Button(btn_frame,command=self.add_data,text="ثبت کړئ",font=("Times new roman",12,"bold"),bg="light blue",fg="black",width=21,bd=1)
        save_btn.grid(row=0,column=0)
        # updata_btn
        updata_btn=Button(btn_frame,text="تبدیل کړئ",command=self.update_data,font=("Times new roman",11,"bold"),bg="light blue",fg="black",width=21,bd=1)
        updata_btn.grid(row=0,column=1)
        # Delete_btn
        Delete_btn=Button(btn_frame,text="حذف کړئ",command=self.delete_data,font=("Times new roman",11,"bold"),bg="light blue",fg="black",width=20,bd=1)
        Delete_btn.grid(row=0,column=2)
        # Reset_btn
        Reset_btn=Button(btn_frame,text="خراب کول",command=self.Reset_data,font=("Times new roman",11,"bold"),bg="light blue",fg="black",width=21,bd=1)
        Reset_btn.grid(row=0,column=3)

        # Take photo and updata photo button frame
        btn_frame1=Frame(Class_Student_frame,bd=2,relief=RIDGE,bg="white")
        btn_frame1.place(x=0,y=233,width=785,height=35)

        # Take_phone_btn
        Take_photo_btn=Button(btn_frame1,text="عکس اخیستل ",command=self.generate_dataset,font=("Times new roman",11,"bold"),bg="light blue",fg="black",width=43,bd=1)
        Take_photo_btn.grid(row=0,column=0)

        # update_phone_sample_btn
        Take_photo_btn=Button(btn_frame1,text="عکس تبدیلول",font=("Times new roman",11,"bold"),bg="light blue",fg="black",width=42,bd=1)
        Take_photo_btn.grid(row=0,column=1)

        # ========================================= Right Label frame===============================================================
        
        Right_frame=LabelFrame(main_frame,bd=2,bg="white",relief=RIDGE,text="زده کونکو پلټل ", font=("Bahij zar",12,"bold"))
        Right_frame.place(x=820,y=10,width=690,height=580)

        search_img_frame = LabelFrame(
            Right_frame,
            text="Student Picture",
            font=("times new roman",12,"bold")
        )
        search_img_frame.place(x=470,y=0,width=200,height=220)

        self.lbl_search_img = Label(search_img_frame)
        self.lbl_search_img.place(x=10,y=10,width=180,height=180)

    
    
        # Right_image=Image.open(r"C:\Users\Mtiullah Sabiri\Desktop\project folder\python code files\new images\Student.jpg")
        # Right_image=Right_image.resize((220,150),Image.Resampling.LANCZOS)
        # self.photoRight_imag=ImageTk.PhotoImage(Right_image)

        # f_lbl=Label(Right_frame,image=self.photoRight_imag)
        # f_lbl.place(x=450,y=0,width=220,height=150)

        # ====================================================== Search system ===========================================================

        Search_frame=LabelFrame(Right_frame,bd=2,bg="white",relief=RIDGE,text="د پلټلو ساحه ", font=("time new roman",12,"bold"))
        Search_frame.place(x=5,y=170,width=455,height=100 )

        #search buttom label
        Search_label=Label(Search_frame,text="پلټنه په اساس د؛",font=("times new roman",10,"bold"),bg="light green",width=10) 
        Search_label.grid(row=0,column=0,padx=100,sticky=W)

        Search_combo=ttk.Combobox(Search_frame,font=("times new roman",10,),width=10,state="readonly")
        Search_combo["values"]=("Slecet","Roll_No","phone_No")
        Search_combo.current(0)
        Search_combo.grid(row=0,column=0,padx=5,pady=0,sticky=W)


        # Search_btn
        Search_btn=Button(Search_frame,text="وپلټه",font=("times new roman",10,"bold"),bg="light green",fg="black",width=12,)
        Search_btn.grid(row=0,column=0,padx=357)

        Search_entry=ttk.Entry(Search_frame,width=20,font=("Times new roman",11,"bold"))
        Search_entry.grid(row=0,column=0,padx=190,sticky=W,)

        # Show_all_btn
        Show_all_btn=Button(Search_frame,command=self.Fetch_data,text="ټول ښکاره کړه",font=("times new roman",10,"bold")
        ,bg="light green",fg="black",width=13,)
        Show_all_btn.grid(pady=5,padx=0,row=1,column=0,)

        # ===================================================================Left Table====================================================================
        Table_frame=Frame(Right_frame,bd=2,bg="white",relief=RIDGE)
        Table_frame.place(x=5,y=270,width=677,height=280)
        # --------------------------scroll button--------------------------------------------------
        Scroll_x=ttk.Scrollbar(Table_frame,orient=HORIZONTAL)
        Scroll_y=ttk.Scrollbar(Table_frame,orient=VERTICAL)

        self.Student_table=ttk.Treeview(Table_frame,column=("student_id","name","Student_Father_name","Dep","Course","year","sem",
        "div","Roll_no","Gender","DOB","Add","Email","phone_number","Teacher","photo"),
        xscrollcommand=Scroll_x.set,yscrollcommand=Scroll_y.set)

        Scroll_x.pack(side=BOTTOM,fill=X)
        Scroll_y.pack(side=RIGHT,fill=Y)

        Scroll_x.config(command=self.Student_table.xview)
        Scroll_y.config(command=self.Student_table.yview)


        self.Student_table.heading("student_id", text="ګڼه")
        self.Student_table.heading("name", text="نوم")
        self.Student_table.heading("Student_Father_name", text="د پلار نوم")
        self.Student_table.heading("Dep",text="څانګه")
        self.Student_table.heading("Course", text="رشته")
        self.Student_table.heading("year", text="کال",)
        self.Student_table.heading("sem", text="سمسیټر")
        self.Student_table.heading("div", text="صنف")
        self.Student_table.heading("Roll_no", text="د ثبت ")
        self.Student_table.heading("Gender", text="Gender")
        self.Student_table.heading("DOB", text="دزيږيدو ڼیټه")
        self.Student_table.heading("Add", text="بریښنالیک")
        self.Student_table.heading("Email", text="د ټیلیفون شمیره)")
        self.Student_table.heading("phone_number", text="د کور پته ")
        self.Student_table.heading("Teacher", text="استاد")
        self.Student_table.heading("photo", text="د عکس حالت")
        self.Student_table["show"]="headings"

        self.Student_table.column("student_id", width=100)
        self.Student_table.column("name", width=100)
        self.Student_table.column("Student_Father_name", width=100)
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
        self.Student_table.column("phone_number", width=100)
        self.Student_table.column("Teacher", width=100)
        self.Student_table.column("photo", width=100)
        

        self.Student_table.pack(fill=BOTH,expand=1)
        self.Student_table.bind("<ButtonRelease>",self.get_coursor)
        self.Fetch_data()

        # ====================function declaration===================

    def add_data(self):
    
     if self.var_dep.get() == "Select Department" or \
       self.var_Course.get() == "" or \
       self.var_year.get() == "" or \
       self.var_sem.get() == "" or \
       self.var_Student_Father_name.get() == "" or \
       self.var_div.get() == "" or \
       self.var_Roll_no.get() == "" or \
       self.var_Gender.get() == "" or \
       self.var_DOB.get() == "" or \
       self.var_Email.get() == "" or \
       self.var_Phone_number.get() == "" or \
       self.var_add.get() == "" or \
       self.var_Teacher.get() == "" or \
       self.var_radio1.get() == "" or \
       self.var_name.get() == "" :
        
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
                self.var_name.get(),
                self.var_Student_Father_name.get(),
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

# ============================================get cursor========================
    def  get_coursor(self,event=""):
      
     cursor_focus=self.Student_table.focus()
     content=self.Student_table.item(cursor_focus)
     data=content["values"]

     self.var_name.set(data[1]),
     self.var_Student_Father_name.set(data[2]),
     self.var_dep.set(data[3]),
     self.var_Course.set(data[4]),
     self.var_year.set(data[5]),
     self.var_sem.set(data[6]),
     self.var_div.set(data[7]),
     self.var_Roll_no.set(data[8]),
     self.var_Gender.set(data[9]),
     self.var_DOB.set(data[10]),
     self.var_Email.set(data[11]),
     self.var_Phone_number.set(data[12]),
     self.var_add.set(data[13]),
     self.var_Teacher.set(data[14]),
     self.var_radio1.set(data[15])

# ===========================================update_data function========================================    
    def update_data(self):

        if self.var_name.get()=="" or self.var_Roll_no.get()=="":
            messagebox.showerror("Error","Student Name and Roll No required",parent=self.root)
            return

        try:
            Update = messagebox.askyesno("Update","Do you want to update this student?",parent=self.root)

            if Update:

                import mysql.connector

                conn = mysql.connector.connect(
                    host="localhost",
                    user="root",
                    password="root",
                    database="face_recognizer"
                )

                cursor = conn.cursor()

                query = """
                UPDATE student SET
                name=%s,
                Student_Father_name=%s,
                dep=%s,
                course=%s,
                year=%s,
                semester=%s,
                division=%s,
                roll=%s,
                gender=%s,
                dob=%s,
                email=%s,
                phone=%s,
                address=%s,
                teacher=%s,
                photo=%s
                WHERE roll=%s
                """

                values = (
                    self.var_name.get(),
                    self.var_Student_Father_name.get(),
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
                    self.var_radio1.get(),
                    self.var_Roll_no.get()
                )

                cursor.execute(query,values)

                conn.commit()
                self.Fetch_data()
                conn.close()

                messagebox.showinfo("Success","Student updated successfully",parent=self.root)

        except Exception as es:
            messagebox.showerror("Error",f"Error due to {str(es)}",parent=self.root)


# ==========================================DELETE Function ===================================

    def delete_data(self):
        if self.var_Roll_no.get()=="":
            messagebox.showerror("Error"," Just Student Roll no is required",parent=self.root)
        else:
                try:
                    delete=messagebox.askyesno("Studetrn delete pate","Do You want to delete student info",parent=self.root)
                    if delete>0:
                        mydb = mysql.connector.connect(
                            host="localhost",
                            user="root",
                            password="root",
                            database="face_recognizer"
                        )

                        my_cursor = mydb.cursor()

                        query = """
                        delete from student where roll=%s
                        """

                        val=(self.var_Roll_no.get(),)
                        my_cursor.execute(query,val)
                    else:
                        if not delete:
                            return
                    mydb.commit()
                    self.Fetch_data()
                    mydb.close()
                    messagebox.showinfo("Delete", "Studnt Detailes successfully deleted",parent=self.root)
                                
                except Exception as es:

                    messagebox.showerror("Error",f"Due to:{str(es)}",parent=self.root)

# ===============================Reset function====================================

    def Reset_data(self):
        
        self.var_dep.set("Select Department")
        self.var_Course.set("Select Course")
        self.var_year.set("Select Year")
        self.var_sem.set("Select Semester")
        self.var_Student_Father_name.set(" ")
        self.var_name.set("")
        self.var_div.set("")
        self.var_Roll_no.set("")
        self.var_Gender.set("Male")
        self.var_DOB.set("")
        self.var_Email.set("")
        self.var_Phone_number.set("")
        self.var_add.set("")
        self.var_Teacher.set("")
        self.var_radio1.set("")
# ============================================Up load image function====================================================================
    def upload_image(self):
        file_path = filedialog.askopenfilename(
            title="Select Image",
            filetypes=[("Image Files","*.jpg *.png *.jpeg")]
        )

        if file_path:

            self.image_path = file_path

            img = Image.open(file_path)
            img = img.resize((180,180))

            self.photo = ImageTk.PhotoImage(img)

            self.lbl_student_img.config(image=self.photo)
            self.lbl_student_img.image = self.photo
            
# =================================================================generate_dataset================================================
    def generate_dataset(self):
    
        if self.var_Roll_no.get() == "":
            messagebox.showerror("Error", "Roll Number is required", parent=self.root)
            return

        try:

            conn = mysql.connector.connect(
                host="localhost",
                user="root",
                password="root",
                database="face_recognizer"
            )

            cursor = conn.cursor()

            cursor.execute("""
            UPDATE student SET
                name=%s,
                Student_Father_name=%s,
                dep=%s,
                course=%s,
                year=%s,
                semester=%s,
                division=%s,
                gender=%s,
                dob=%s,
                email=%s,
                phone=%s,
                address=%s,
                teacher=%s
            WHERE roll=%s
            """,(
                self.var_name.get(),
                self.var_Student_Father_name.get(),
                self.var_dep.get(),
                self.var_Course.get(),
                self.var_year.get(),
                self.var_sem.get(),
                self.var_div.get(),
                self.var_Gender.get(),
                self.var_DOB.get(),
                self.var_Email.get(),
                self.var_Phone_number.get(),
                self.var_add.get(),
                self.var_Teacher.get(),
                self.var_Roll_no.get()
            ))

            conn.commit()
            self.Fetch_data()
            conn.close()

            # create data folder if not exists
            import os
            if not os.path.exists("data"):
                os.makedirs("data")

            # load face cascade
            face_classifier = cv2.CascadeClassifier(
                cv2.data.haarcascades + "haarcascade_frontalface_default.xml"
            )

            def face_cropped(img):

                gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
                faces = face_classifier.detectMultiScale(gray, 1.3, 5)

                if len(faces) == 0:
                    return None

                for (x,y,w,h) in faces:
                    cropped_face = img[y:y+h, x:x+w]
                    return cropped_face

            cap = cv2.VideoCapture(0)
            img_id = 0
            roll = self.var_Roll_no.get()

            while True:

                ret, my_frame = cap.read()

                if face_cropped(my_frame) is not None:

                    img_id += 1

                    face = cv2.resize(face_cropped(my_frame),(450,450))
                    face = cv2.cvtColor(face, cv2.COLOR_BGR2GRAY)

                    file_name_path = "data/user."+str(roll)+"."+str(img_id)+".jpg"

                    cv2.imwrite(file_name_path, face)

                    cv2.putText(face,str(img_id),(50,50),
                    cv2.FONT_HERSHEY_COMPLEX,2,(0,255,0),2)

                    cv2.imshow("Cropped Face",face)

                if cv2.waitKey(1) == 13 or int(img_id) == 100:
                    break

            cap.release()
            cv2.destroyAllWindows()

            messagebox.showinfo("Result","Generating dataset completed")

        except Exception as es:
            messagebox.showerror("Error",f"Due To : {str(es)}",parent=self.root)

# ==========================================================search system buttons=============================================================
    def show_student_image(self, image_path):
        
        img = Image.open(image_path)
        img = img.resize((180,180))

        photo = ImageTk.PhotoImage(img)

        self.lbl_search_img.config(image=photo)
        self.lbl_search_img.image = photo      

if __name__ == "__main__":
    root=Tk()
    obj = Student(root)
    root.mainloop()