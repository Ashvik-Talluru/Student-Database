from tkinter import*
from tkinter.messagebox import *
from tkinter.scrolledtext import*
from sqlite3 import *

def f1():
        root.withdraw()#mainscreen will leave
        add_st.deiconify()#add screen will show, add_st is a screen

def f2():
        add_st.withdraw()#add screen will leave
        root.deiconify()#mainscreen with show

def f3():
        root.withdraw()
        view_st.deiconify()


def f4():
        view_st.withdraw()
        root.deiconify()

def f5():
        root.withdraw()
        update_st.deiconify()

def f6():
        update_st.withdraw()
        root.deiconify()

def f7():
        root.withdraw()
        delete_st.deiconify()

def f8():
        delete_st.withdraw()
        root.deiconify()

def addinput():
    con= None
    try:
                con = connect("students.db")
                sql = "create table if not exists student (rno int primary key, name text, marks int)  "
                cursor = con.cursor()
                cursor.execute(sql)
                rno=0
                name= ''
                marks = 0
                sql = "insert into student values('%d','%s','%d')"#% shows type of data inputted
                rno= add_st_entrno.get()
                name = add_st_entname.get()
                marks = add_st_entmarks.get()
                if (rno and name and marks):
                        cursor.execute(sql % (int(rno), name, int(marks)))
                        showinfo("inserted")
                elif((rno and name and marks)==''):
                        showinfo("Insert all records please")
                elif(rno<0):
                        showinfo("Please insert positive ingegers")
                elif(marks<0 or marks>100):
                        showinfo("Marks should be in the range of 0 to 100")
                elif not(("A" <= name and name <="Z") or (a <-name and name <= "z")):
                        showinfo("name should contain alphabets")
                elif (name.len<2):
                        raise ValueError ("name must be at lease 2 characters long")
                else:
                        showinfo("good to go")
                con.commit()#undo button
    except Exception as e:
            print("issues", e)
            con.rollback()
    finally:
            if con is not None:
                    con.close()#con=connection to database, use it to close the database irrespective

def deleteinput():
        con=None
        try:
                con= connect("students.db")
                sql="delete from student where rno='%d'"
                cursor=con.cursor()
                rno=int(delete_st_entrno.get())
                cursor.execute(sql % rno)
                if cursor.rowcount == 1:#if action done, that row will become 1
                        con.commit()
                        showinfo("Record Deleted")
                else:
                        showinfo("Record does not exsist")
                con.commit()
        except Exception as e:
                print("issues", e)
                con.rollback()
        finally:
                if con is not None:
                        con.close()

def viewstudent():
        con=None
        try:
                con= connect("students.db")
                sql = "select * from student"
                cursor = con.cursor()
                cursor.execute(sql)
                data = cursor.fetchall()
                for d in data:
                        print("rno",d[0], "name", d[1], "marks", d[2])#d[0], d[1],  d[2] are your rno, name and marks respectively
        except Exception as e:
                print("issues", e)
        finally:
                if con is not None:
                        con.close()
                

root=Tk()
root.title("S.M.S")
root.geometry("400x200+400+200")
root.configure(background='powderblue')

b1= Button(root,text = "ADD",pady=10, padx=40, width= 10, command=f1)
b1.pack()
b1.place(x=120,y=30)


b4= Button(root,text = "DELETE",pady=10, padx=40, width= 10, command=f7)
b4.pack()
b4.place(x=120,y=90)


b3=Button(root,text = "VIEW", pady=10, padx=40, width=10, command=viewstudent)
b3.pack()
b3.place(x=120,y=150)


add_st = Toplevel(root)
add_st.title("Add Student")
add_st.geometry("500x500+400+200")
add_st.configure(background='mint cream')

add_st_lblrno = Label(add_st,text="Enter rol number", font=('arial', 18,'bold'))
add_st_entrno =Entry(add_st, bd=5, font=('arial', 18, 'bold'))
add_st_lblname= Label(add_st, text="Enter Name",font=('arial', 18,'bold'))
add_st_entname = Entry(add_st, bd=5, font=('arial', 18, 'bold'))
add_st_btnsave =Button(add_st, text="Save", font=('arial',18,'bold'), command= addinput)
add_st_btnback =Button(add_st, text="Back", font=('arial',18,'bold'), command= f2)
add_st_lblmarks= Label(add_st, text="Enter Marks",font=('arial', 18,'bold'))
add_st_entmarks = Entry(add_st, bd=5, font=('arial', 18, 'bold'))

add_st_lblrno.pack(pady=10)
add_st_entrno.pack(pady=10)
add_st_lblname.pack(pady=10)
add_st_entname.pack(pady=10)
add_st_lblmarks.pack(pady=10)
add_st_entmarks.pack(pady=10)
add_st_btnsave.pack(pady=10)
add_st_btnback.pack(pady=10)
add_st.withdraw()

view_st = Toplevel(root)
view_st.title("View Student")
view_st.geometry("500x500+400+200")
view_st.configure(background='lavender')

view_st_data= ScrolledText(view_st, width=28, height=10, font=('arial', 18,'bold'))
view_st_btnback= Button(view_st, text='Back',  font=('arial', 18,'bold'), command=f2)

view_st_data.pack(pady=10)
view_st_btnback.pack(pady=10)
view_st.withdraw()

delete_st = Toplevel (root)
delete_st.title("Delete Student")
delete_st.geometry("500x500+400+200")


delete_st_lblrno = Label(delete_st, text="enter rno", font=('arial', 18,'bold'))
delete_st_entrno = Entry(delete_st, bd=5, font=('arial', 18, 'bold'))
delete_st_btndelete = Button(delete_st, text="delete", font=('arial',18,'bold'), command= deleteinput)
delete_st_btnback = Button(delete_st, text="Back",  font=('arial',18,'bold'), command= f8)



delete_st_lblrno.pack(pady=10)
delete_st_entrno.pack(pady=10)
delete_st_btndelete.pack(pady=10)
delete_st_btnback.pack(pady=10)
delete_st.withdraw()

root.mainloop()






