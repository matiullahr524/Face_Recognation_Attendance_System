from tkinter import *
from tkinter import ttk
from PIL import Image,ImageTk
from Student import Student 
 


class Face_Recognation_System:
    def __init__(self,root):
        self.root=root
        self.root.geometry("1530x790+0+0")
        self.root.title("Face Recognation System")
        


        # First image
        img1=Image.open(r"C:\Users\Mtiullah Sabiri\Desktop\project folder\python code files\new images\top.jpg")
        # img1=img1.resize((500,130),Image.ANTIALIAS)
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
        title_lbl=Label(B_img,text="دمخ پیژندي پر اساس  د زده کونکو حاضري سیسټم "
        ,font=("Bahij zar",30,"bold"),bg="white",fg="black" )
        title_lbl.place(x=0,y=-6,width=1530,height=50)


        # student Button 
        img4=Image.open(r"C:\Users\Mtiullah Sabiri\Desktop\project folder\python code files\new images\S.JPG")
        img4=img4.resize((200,200),Image.Resampling.LANCZOS)
        self.photoimg4=ImageTk.PhotoImage(img4)

        b1=Button(B_img,image=self.photoimg4,command=self.details,cursor="hand2")
        b1.place(x=100,y=80,width=220,height=220)

        b1_1=Button(B_img,text="Student_Details",command=self.details,cursor="hand2",font=("times new roman",12,"bold"),bg="darkblue",fg="white")
        b1_1.place(x=100,y=260,width=220,height=40)
           

        # Face Detector 
        img5=Image.open(r"C:\Users\Mtiullah Sabiri\Desktop\project folder\python code files\new images\face.jpeg")
        img5=img5.resize((220,220),Image.Resampling.LANCZOS)
        self.photoimg5=ImageTk.PhotoImage(img5)

        b1=Button(B_img,image=self.photoimg5,cursor="hand2")
        b1.place(x=360,y=80,width=220,height=220)

        b1_1=Button(B_img,text="Face Detector",cursor="hand2" ,font=("times new roman",12,"bold"),bg="darkblue",fg="white")
        b1_1.place(x=360,y=260,width=220,height=40)

        # Attendace Tracer  
        img6=Image.open(r"C:\Users\Mtiullah Sabiri\Desktop\project folder\python code files\new images\\ne.jpg")
        img6=img6.resize((200,200),Image.Resampling.LANCZOS)
        self.photoimg6=ImageTk.PhotoImage(img6)

        b1=Button(B_img,image=self.photoimg6,cursor="hand2")
        b1.place(x=950,y=80,width=220,height=220)

        b1_1=Button(B_img,text="Attendace Tracer",cursor="hand2" ,font=("times new roman",12,"bold"),bg="darkblue",fg="white")
        b1_1.place(x=950,y=260,width=220,height=40)

        # Help desk button   
        img7=Image.open(r"C:\Users\Mtiullah Sabiri\Desktop\project folder\python code files\new images\help.jpg")
        img7=img7.resize((200,200),Image.Resampling.LANCZOS)
        self.photoimg7=ImageTk.PhotoImage(img7)

        b1=Button(B_img,image=self.photoimg7,cursor="hand2")
        b1.place(x=1200,y=80,width=220,height=220)

        b1_1=Button(B_img,text="Help desk ",cursor="hand2" ,font=("times new roman",12,"bold"),bg="darkblue",fg="white")
        b1_1.place(x=1200,y=260,width=220,height=40) 

        # Train face Tracer  
        img8=Image.open(r"C:\Users\Mtiullah Sabiri\Desktop\project folder\python code files\new images\train.jpg")
        img8=img8.resize((200,200),Image.Resampling.LANCZOS)
        self.photoimg8=ImageTk.PhotoImage(img8)

        b1=Button(B_img,image=self.photoimg8,cursor="hand2")
        b1.place(x=100,y=380,width=220,height=200)

        b1_1=Button(B_img,text="Train Face For The Student",cursor="hand2" ,font=("times new roman",12,"bold"),bg="darkblue",fg="white")
        b1_1.place(x=100,y=580,width=220,height=40)

        # photos button   
        img9=Image.open(r"C:\Users\Mtiullah Sabiri\Desktop\project folder\python code files\new images\photo.jpg")
        img9=img9.resize((200,200),Image.Resampling.LANCZOS)
        self.photoimg9=ImageTk.PhotoImage(img9)

        b1=Button(B_img,image=self.photoimg9,cursor="hand2")
        b1.place(x=360,y=396,width=220,height=210)

        b1_1=Button(B_img,text="Show photoes of all persons",cursor="hand2" ,font=("times new roman",12,"bold"),bg="darkblue",fg="white")
        b1_1.place(x=360,y=580,width=220,height=40)

        # Devolper information  button   
        img10=Image.open(r"C:\Users\Mtiullah Sabiri\Desktop\project folder\python code files\new images\dev.jpg")
        img10=img10.resize((200,200),Image.Resampling.LANCZOS)
        self.photoimg10=ImageTk.PhotoImage(img10)

        b1=Button(B_img,image=self.photoimg10,cursor="hand2")
        b1.place(x=950,y=396,width=220,height=200)

        b1_1=Button(B_img,text="Devolper button ",cursor="hand2" ,font=("times new roman",12,"bold"),bg="darkblue",fg="white")
        b1_1.place(x=950,y=580,width=220,height=40)

        # EXit button   
        img11=Image.open(r"C:\Users\Mtiullah Sabiri\Desktop\project folder\python code files\new images\exit.jpg")
        img11=img11.resize((200,200),Image.Resampling.LANCZOS)
        self.photoimg11=ImageTk.PhotoImage(img11)

        b1=Button(B_img,image=self.photoimg11,cursor="hand2")
        b1.place(x=1200,y=380,width=220,height=220)

        b1_1=Button(B_img,text="EXIT  ",cursor="hand2" ,font=("times new roman",12,"bold"),bg="darkblue",fg="white")
        b1_1.place(x=1200,y=580,width=220,height=40)


        # ======================Functions===============================

            
    def details(self):
           self.new_window=Toplevel(self.root)
           self.app=Student(self.new_window)
          



if __name__ == "__main__":
      root=Tk()
      obj = Face_Recognation_System(root)
      root.mainloop()
