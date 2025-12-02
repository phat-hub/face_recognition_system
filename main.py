############################################# IMPORTING ################################################
import tkinter as tk
from tkinter import ttk
from tkcalendar import DateEntry
from tkinter import messagebox as mess
import tkinter.simpledialog as tsd
import cv2,os
import csv
import numpy as np
from PIL import Image
import pandas as pd
import datetime
import time
import sqlite3
from tkinter import END
import openpyxl
from tkinter import filedialog
import unicodedata
import glob
import json


############################################# FUNCTIONS ################################################

def assure_path_exists(path):
    dir = os.path.dirname(path)
    if not os.path.exists(dir):
        os.makedirs(dir)

##################################################################################

def tick():
    time_string = time.strftime('%H:%M:%S')
    clock.config(text=time_string)
    clock.after(200,tick)

###################################################################################

def contact():
    mess._show(title='Contact us', message="Please contact us on : 'shubhamkumar8180323@gmail.com' ")

###################################################################################

def remove_accents(input_str):
    nfkd_form = unicodedata.normalize('NFKD', input_str)
    return ''.join([c for c in nfkd_form if not unicodedata.combining(c)])

###################################################################################

def check_haarcascadefile():
    exists = os.path.isfile("haarcascade_frontalface_default.xml")
    if exists:
        pass
    else:
        mess._show(title='Some file missing', message='Please contact us for help')
        window.destroy()

###################################################################################

def save_pass():
    assure_path_exists("Models/")
    exists1 = os.path.isfile("Models\psd.txt")
    if exists1:
        tf = open("Models\psd.txt", "r")
        key = tf.read()
    else:
        master.destroy()
        new_pas = tsd.askstring('Không tìm thấy mật khẩu', 'Vui lòng nhập mật khẩu mới', show='*')
        if new_pas == None:
            mess._show(title='Mật khẩu trống', message='Mật khẩu không được thiết lập! Vui lòng thử lại!!')
        else:
            tf = open("Models\psd.txt", "w")
            tf.write(new_pas)
            mess._show(title='Đăng ký mật khẩu thành công', message='Mật khẩu mới đã được đăng ký thành công!!')
            return
    op = (old.get())
    newp= (new.get())
    nnewp = (nnew.get())
    if (op == key):
        if(newp == nnewp):
            txf = open("Models\psd.txt", "w")
            txf.write(newp)
        else:
            mess._show(title='Lỗi', message='Vui lòng nhập lại mật khẩu mới!')
            return
    else:
        mess._show(title='Sai mật khẩu', message='Vui lòng nhập lại mật khẩu cũ!')
        return
    mess._show(title='Thay đổi mật khẩu thành công', message='Mật khẩu đã được thay đổi thành công!!')
    master.destroy()

###################################################################################

def change_pass():
    global master
    master = tk.Tk()
    master.geometry("500x160")
    master.resizable(False,False)
    master.title("Đổi mật khẩu")
    master.configure(background="white")
    lbl4 = tk.Label(master,text='    Nhập mật khẩu cũ',bg='white',font=('Time New Roman', 12, ' bold '))
    lbl4.place(x=10,y=10)
    global old
    old=tk.Entry(master,width=25 ,fg="black",relief='solid',font=('Time New Roman', 12, ' bold '),show='*')
    old.place(x=195,y=10)
    lbl5 = tk.Label(master, text='   Nhập mật khẩu mới', bg='white', font=('Time New Roman', 12, ' bold '))
    lbl5.place(x=10, y=45)
    global new
    new = tk.Entry(master, width=25, fg="black",relief='solid', font=('Time New Roman', 12, ' bold '),show='*')
    new.place(x=195, y=45)
    lbl6 = tk.Label(master, text='Xác nhận mật khẩu mới', bg='white', font=('Time New Roman', 12, ' bold '))
    lbl6.place(x=10, y=80)
    global nnew
    nnew = tk.Entry(master, width=25, fg="black", relief='solid',font=('Time New Roman', 12, ' bold '),show='*')
    nnew.place(x=195, y=80)
    cancel=tk.Button(master,text="Thoát", command=master.destroy ,fg="black"  ,bg="red" ,height=1,width=25 , activebackground = "white" ,font=('Time New Roman', 10, ' bold '))
    cancel.place(x=200, y=120)
    save1 = tk.Button(master, text="Lưu", command=save_pass, fg="black", bg="#00fcca", height = 1,width=25, activebackground="white", font=('Time New Roman', 10, ' bold '))
    save1.place(x=10, y=120)
    master.mainloop()

#####################################################################################

def psw():
    assure_path_exists("Models/")
    exists1 = os.path.isfile("Models\psd.txt")
    if exists1:
        tf = open("Models\psd.txt", "r")
        key = tf.read()
    else:
        new_pas = tsd.askstring('Không tìm thấy mật khẩu', 'Vui lòng nhập mật khẩu mới', show='*')
        if new_pas == None:
            mess._show(title='Mật khẩu trống', message='Mật khẩu không được thiết lập! Vui lòng thử lại!!')
        else:
            tf = open("Models\psd.txt", "w")
            tf.write(new_pas)
            mess._show(title='Đăng ký mật khẩu thành công', message='Mật khẩu mới đã được đăng ký thành công!!')
            return
    password = tsd.askstring('Mật khẩu', 'Nhập mật khẩu', show='*')
    if (password == key):
        open_student_window()  # Mở cửa sổ danh sách sinh viên
    elif (password == None):
        pass
    else:
        mess._show(title='Sai mật khẩu', message='Bạn đã nhập sai mật khẩu!')

#####################################################################################

def open_course_window():
    # Yêu cầu mật khẩu (giống psw)
    assure_path_exists("Models/")
    exists1 = os.path.isfile("Models\\psd.txt")
    if exists1:
        tf = open("Models\\psd.txt", "r")
        key = tf.read()
        tf.close()
    else:
        new_pas = tsd.askstring('Không tìm thấy mật khẩu', 'Vui lòng nhập mật khẩu mới', show='*')
        if new_pas is None:
            mess._show(title='Mật khẩu trống', message='Mật khẩu không được thiết lập! Vui lòng thử lại!!')
            return
        tf = open("Models\\psd.txt", "w")
        tf.write(new_pas)
        tf.close()
        mess._show(title='Đăng ký mật khẩu thành công', message='Mật khẩu mới đã được đăng ký thành công!!')
        return

    password = tsd.askstring('Mật khẩu', 'Nhập mật khẩu', show='*')
    if password != key:
        if password is None:
            return
        mess._show(title='Sai mật khẩu', message='Bạn đã nhập sai mật khẩu!')
        return

    # Nếu mật khẩu đúng -> mở cửa sổ quản lý môn học
    create_course_table()
    win = tk.Toplevel(window)
    win.title("Quản lý môn học")
    win.geometry("480x420")
    win.configure(bg="#c79cff")

    # Treeview hiển thị courses
    tree = ttk.Treeview(win, columns=('course_id','course_name'), show='headings', height=8)
    tree.heading('course_id', text='Mã môn')
    tree.heading('course_name', text='Tên môn')
    tree.column('course_id', width=120)
    tree.column('course_name', width=320)
    tree.place(x=20, y=20)

    # Form nhập
    tk.Label(win, text="Mã môn:", bg="#c79cff").place(x=20, y=320)
    entry_cid = tk.Entry(win, width=20)
    entry_cid.place(x=100, y=320)

    tk.Label(win, text="Tên môn:", bg="#c79cff").place(x=20, y=350)
    entry_cname = tk.Entry(win, width=40)
    entry_cname.place(x=100, y=350)

    def load_courses():
        for r in tree.get_children():
            tree.delete(r)
        conn = sqlite3.connect("students.db")
        cursor = conn.cursor()
        cursor.execute("SELECT course_id, course_name FROM courses ORDER BY course_id")
        for row in cursor.fetchall():
            tree.insert('', 'end', values=row)
        conn.close()
        # cập nhật combobox chính (nếu đã tạo)
        try:
            load_courses_to_dropdown()
        except:
            pass

    def add_course():
        cid = entry_cid.get().strip()
        cname = entry_cname.get().strip()
        if not cid:
            mess.showwarning("Thiếu thông tin", "Mã môn không được để trống!")
            return
        if not cname:
            mess.showwarning("Thiếu thông tin", "Tên môn không được để trống!")
            return
        conn = sqlite3.connect("students.db")
        cursor = conn.cursor()
        cursor.execute("SELECT * FROM courses WHERE course_id=?", (cid,))
        if cursor.fetchone():
            mess.showinfo("Trùng mã", f"Mã môn {cid} đã tồn tại!")
            conn.close()
            return
        cursor.execute("INSERT INTO courses (course_id, course_name) VALUES (?, ?)", (cid, cname))
        conn.commit()
        conn.close()
        entry_cid.delete(0, END)
        entry_cname.delete(0, END)
        mess.showinfo("Thành công", f"Đã tạo môn {cname} ({cid})")
        load_courses()

    def delete_course():
        sel = tree.selection()
        if not sel:
            mess.showwarning("Cảnh báo", "Vui lòng chọn môn muốn xóa!")
            return
        cid = tree.item(sel, 'values')[0]
        confirm = mess.askyesno("Xác nhận", f"Bạn có chắc muốn xóa môn {cid} không? (Mọi điểm danh liên quan **không** bị xóa)")
        if not confirm:
            return
        conn = sqlite3.connect("students.db")
        cursor = conn.cursor()
        cursor.execute("DELETE FROM courses WHERE course_id=?", (cid,))
        conn.commit()
        conn.close()
        mess.showinfo("Đã xóa", f"Đã xóa môn {cid}")
        load_courses()

    btn_add = tk.Button(win, text="Tạo môn", command=add_course, bg="#00fcca")
    btn_add.place(x=100, y=380)
    btn_del = tk.Button(win, text="Xóa môn", command=delete_course, bg="#ff7221")
    btn_del.place(x=200, y=380)
    btn_close = tk.Button(win, text="Đóng", command=win.destroy)
    btn_close.place(x=320, y=380)

    load_courses()


def open_student_window():
    """Mở cửa sổ hiển thị danh sách sinh viên"""
    student_win = tk.Toplevel()
    student_win.title("Thông tin sinh viên")
    student_win.geometry("400x400")

    # Treeview hiển thị danh sách sinh viên
    tv = ttk.Treeview(student_win, columns=('student_id', 'name'), show='headings')
    tv.heading('student_id', text="MSSV")
    tv.heading('name', text="Tên sinh viên")
    tv.column('student_id', width=100)
    tv.column('name', width=250)
    tv.pack(pady=10)

    # Kết nối SQLite và hiển thị dữ liệu
    def load_students():
        conn = sqlite3.connect("students.db")
        cursor = conn.cursor()
        cursor.execute("SELECT student_id, name FROM students")
        records = cursor.fetchall()
        conn.close()

        # Xóa dữ liệu cũ trước khi tải mới
        for row in tv.get_children():
            tv.delete(row)

        # Hiển thị dữ liệu mới
        for row in records:
            tv.insert('', 'end', values=row)

    load_students()  # Gọi khi mở cửa sổ

    # Hàm xóa sinh viên được chọn
    def delete_student():
        selected_item = tv.selection()
        if not selected_item:
            mess.showwarning("Cảnh báo", "Vui lòng chọn một sinh viên để xóa!")
            return

        student_id, student_name = tv.item(selected_item, 'values')  # Lấy ID và tên sinh viên
        confirm = mess.askyesno("Xác nhận", f"Bạn có chắc muốn xóa sinh viên có ID {student_id} không?")
        
        if confirm:
            conn = sqlite3.connect("students.db")
            cursor = conn.cursor()

            try:
                # Kiểm tra xem sinh viên có trong bảng attendance hay không
                cursor.execute("SELECT COUNT(*) FROM attendance WHERE student_id=?", (student_id,))
                attendance_count = cursor.fetchone()[0]

                if attendance_count > 0:
                    # Nếu tồn tại trong attendance, tiến hành xóa
                    cursor.execute("DELETE FROM attendance WHERE student_id=?", (student_id,))

                # Xóa sinh viên khỏi bảng students
                cursor.execute("DELETE FROM students WHERE student_id=?", (student_id,))
                conn.commit()

                # Xóa ảnh liên quan đến sinh viên trong Dataset/
                image_pattern = f"Dataset/{student_name}.{student_id}.*.jpg"
                images = glob.glob(image_pattern)
                for img in images:
                    os.remove(img)  # Xóa từng ảnh

                mess.showinfo("Thông báo", "Xóa sinh viên và dữ liệu liên quan thành công!")

            except Exception as e:
                mess.showerror("Lỗi", f"Xảy ra lỗi khi xóa dữ liệu: {e}")

            finally:
                try:
                    cursor.execute("SELECT COUNT(*) FROM students")
                    res = cursor.fetchone()[0]  # Lấy số lượng sinh viên còn lại
                except sqlite3.OperationalError:
                    res = 0  # Nếu bảng không tồn tại, đặt res = 0

                conn.close()

                message.configure(text=f'Số sinh viên đã đăng ký: {res}')
                fetch_attendance_by_date(datetime.datetime.today().strftime('%Y-%m-%d'))
                load_students()  # Cập nhật lại danh sách sinh viên


    # Nút Xóa
    btn_delete = tk.Button(student_win, text="Xóa", command=delete_student, bg="red", fg="white", font=('Arial', 12))
    btn_delete.pack(pady=5)

    # Nút Thoát
    btn_exit = tk.Button(student_win, text="Thoát", command=student_win.destroy, bg="gray", fg="white", font=('Arial', 12))
    btn_exit.pack(pady=5)

######################################################################################

def clear():
    txt.delete(0, 'end')
    res = "1)Take Images  >>>  2)Save Profile"
    message1.configure(text=res)


def clear2():
    txt2.delete(0, 'end')
    res = "1)Take Images  >>>  2)Save Profile"
    message1.configure(text=res)

#######################################################################################

def create_database():
    """Tạo bảng students nếu chưa tồn tại"""
    conn = sqlite3.connect("students.db")
    cursor = conn.cursor()
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS students (
            student_id TEXT PRIMARY KEY,
            name TEXT NOT NULL
        )
    ''')
    conn.commit()
    conn.close()

def create_course_table():
    """Tạo bảng courses nếu chưa tồn tại"""
    conn = sqlite3.connect("students.db")
    cursor = conn.cursor()
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS courses (
            course_id TEXT PRIMARY KEY,
            course_name TEXT NOT NULL
        )
    ''')
    conn.commit()
    conn.close()

def load_courses_to_dropdown():
    conn = sqlite3.connect("students.db")
    cursor = conn.cursor()
    cursor.execute("SELECT course_id, course_name FROM courses ORDER BY course_id")
    rows = cursor.fetchall()
    conn.close()
    values = [f"{r[0]} - {r[1]}" for r in rows]
    course_dropdown['values'] = values
    if values:
        course_dropdown.current(0)

###################################################################################

def save_to_database(student_id, name):
    """Lưu thông tin vào SQLite"""
    conn = sqlite3.connect("students.db")
    cursor = conn.cursor()
    
    # Kiểm tra nếu MSSV đã tồn tại
    cursor.execute("SELECT * FROM students WHERE student_id = ?", (student_id,))
    existing = cursor.fetchone()
    
    if existing:
        print(f"Mã số sinh viên {student_id} đã tồn tại!")
        mess.showinfo("Thông báo", f"Mã số sinh viên {student_id} đã tồn tại!")
    else:
        cursor.execute("INSERT INTO students (student_id, name) VALUES (?, ?)", (student_id, name))
        conn.commit()
        print(f"Đã lưu: {student_id} - {name}")
    
    conn.close()

###################################################################################

def TakeImages():
    check_haarcascadefile()
    assure_path_exists("Dataset/")
    
    # Tạo database nếu chưa có
    create_database()
    
    student_id = txt.get()
    name = txt2.get()
    # Lọc bỏ dấu tiếng Việt trong tên
    name = remove_accents(name)
    
    if not (student_id.isdigit() and len(student_id) == 10):
        mess.showinfo("Thông báo", "Mã số sinh viên phải gồm đúng 10 chữ số và không được bỏ trống!")
        return
    
    conn = sqlite3.connect("students.db")
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM students WHERE student_id = ?", (student_id,))
    existing = cursor.fetchone()
    conn.close()
    if existing:
        print(f"Mã số sinh viên {student_id} đã tồn tại!")
        mess.showinfo("Thông báo", f"Mã số sinh viên {student_id} đã tồn tại!")
        return
    
    if name.replace(" ", "").isalpha():  # Kiểm tra tên hợp lệ (cho phép khoảng trắng)
        cam = cv2.VideoCapture(0)
        harcascadePath = "haarcascade_frontalface_default.xml"
        detector = cv2.CascadeClassifier(harcascadePath)
        sampleNum = 0

        while True:
            ret, img = cam.read()
            img = cv2.flip(img, 1)  # Lật ảnh cho đúng chiều
            gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
            faces = detector.detectMultiScale(gray, 1.3, 5)

            for (x, y, w, h) in faces:
                cv2.rectangle(img, (x, y), (x + w, y + h), (255, 0, 0), 2)
                sampleNum += 1
                cv2.imwrite(f"Dataset/{name}.{student_id}.{sampleNum}.jpg", gray[y:y+h, x:x+w])
                cv2.imshow('Taking Images', img)

            if cv2.waitKey(100) & 0xFF == ord('q') or sampleNum > 100:
                break

        cam.release()
        cv2.destroyAllWindows()

        # Lưu vào database
        save_to_database(student_id, name)


    else:
        mess.showinfo("Thông báo", "Tên phải hợp lệ và không được bỏ trống!")

########################################################################################

def TrainImages():
    check_haarcascadefile()
    assure_path_exists("Models/")
    
    recognizer = cv2.face.LBPHFaceRecognizer_create()
    harcascadePath = "haarcascade_frontalface_default.xml"
    detector = cv2.CascadeClassifier(harcascadePath)
    
    faces, Ids = getImagesAndLabels("Dataset")
    
    if len(faces) == 0:
        print("Không có dữ liệu khuôn mặt để huấn luyện!")
        mess.showinfo("Thông báo", "Vui lòng cung cấp đầy đủ thông tin!")
        return
    
    recognizer.train(faces, np.array(Ids, dtype=np.int32))
    recognizer.save("Models/Trainner.yml")

    txt.delete(0, END)
    txt2.delete(0, END)
    
    mess.showinfo("Thông báo", "Lưu thông tin sinh viên thành công!")
    message.configure(text=f"Số sinh viên đã đăng ký: {len(set(Ids))}")

def getImagesAndLabels(path):
    import json
    imagePaths = [os.path.join(path, f) for f in os.listdir(path) if f.endswith(".jpg")]
    faces = []
    Ids = []
    id_map = {}  # face_id -> student_id
    
    conn = sqlite3.connect("students.db")
    cursor = conn.cursor()
    
    for imagePath in imagePaths:
        try:
            pilImage = Image.open(imagePath).convert('L')
            imageNp = np.array(pilImage, 'uint8')

            file_name = os.path.basename(imagePath)
            student_id = file_name.split(".")[1]

            cursor.execute("SELECT * FROM students WHERE student_id = ?", (student_id,))
            student = cursor.fetchone()

            if student:
                # Tạo face_id nhỏ, tránh tràn int32
                face_id = abs(hash(student_id)) % (2**31)
                faces.append(imageNp)
                Ids.append(face_id)

                # Lưu ánh xạ
                id_map[str(face_id)] = student_id
            else:
                print(f"Ảnh {file_name} không có trong database, bỏ qua!")

        except Exception as e:
            print(f"Lỗi xử lý ảnh {imagePath}: {e}")

    conn.close()

    # ✅ Lưu ánh xạ vào file JSON
    with open("id_map.json", "w") as f:
        json.dump(id_map, f)

    return faces, Ids

###########################################################################################

def TrackImages():
    check_haarcascadefile()
    for k in tv.get_children():
        tv.delete(k)
    
    # Kiểm tra có môn được chọn không
    try:
        selected_course = course_var.get()
    except NameError:
        selected_course = ''

    if not selected_course:
        mess.showwarning("Thiếu môn học", "Vui lòng chọn môn học trước khi điểm danh!")
        return

    # Tách mã môn (định dạng 'CODE - Name' như trong combobox)
    course_id = selected_course.split(" - ")[0].strip()

    recognizer = cv2.face.LBPHFaceRecognizer_create()
    model_path = "Models/Trainner.yml"
    
    if not os.path.isfile(model_path):
        mess._show(title='Thiếu dữ liệu', message='Vui lòng bấm "Lưu Hồ Sơ" để tạo dữ liệu nhận diện!')
        return
    
    recognizer.read(model_path)
    faceCascade = cv2.CascadeClassifier("haarcascade_frontalface_default.xml")
    if os.path.exists("id_map.json"):
        with open("id_map.json", "r") as f:
            id_map = json.load(f)
    else:
        id_map = {}


    # Kết nối SQLite
    conn = sqlite3.connect("students.db")
    cursor = conn.cursor()

    # Tạo bảng điểm danh nếu chưa có
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS attendance (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            student_id TEXT,
            name TEXT,
            course_id TEXT,
            date TEXT,
            time TEXT
        )
    """)
    conn.commit()

    cam = cv2.VideoCapture(0)
    font = cv2.FONT_HERSHEY_SIMPLEX
    
    while True:
        ret, im = cam.read()
        im = cv2.flip(im, 1)
        gray = cv2.cvtColor(im, cv2.COLOR_BGR2GRAY)
        faces = faceCascade.detectMultiScale(gray, 1.2, 5)

        for (x, y, w, h) in faces:
            cv2.rectangle(im, (x, y), (x + w, y + h), (225, 0, 0), 2)
            serial, conf = recognizer.predict(gray[y:y + h, x:x + w])
            
            if conf < 50:  # Chỉ nhận diện nếu độ tin cậy cao
                ts = time.time()
                date = datetime.datetime.fromtimestamp(ts).strftime('%d-%m-%Y')
                timeStamp = datetime.datetime.fromtimestamp(ts).strftime('%H:%M:%S')

                # Truy vấn dữ liệu sinh viên từ SQLite
                student_id = id_map.get(str(serial))  # Lấy MSSV gốc từ ánh xạ
                if student_id:
                    cursor.execute("SELECT name, student_id FROM students WHERE student_id = ?", (student_id,))
                    student = cursor.fetchone()
                else:
                    student = None

                if student:
                    name, student_id = student
                    attendance_data = (student_id, name, course_id, date, timeStamp)

                    # Kiểm tra xem sinh viên đã điểm danh trong ngày chưa
                    cursor.execute("SELECT * FROM attendance WHERE student_id=? AND date=?", (student_id, date))
                    exists = cursor.fetchone()
                    
                    if not exists:
                        cursor.execute("INSERT INTO attendance (student_id, name, course_id, date, time) VALUES (?, ?, ?, ?, ?)", attendance_data)
                        conn.commit()
                    
                    display_name = f"{name} ({student_id})"
                else:
                    display_name = "Unknown"
            else:
                display_name = "Unknown"

            cv2.putText(im, display_name, (x, y + h), font, 1, (255, 255, 255), 2)

        cv2.imshow('Điểm danh', im)
        if cv2.waitKey(1) == ord('q'):
            break

    cam.release()
    cv2.destroyAllWindows()

    # Hiển thị danh sách điểm danh lên giao diện `tv`
    cursor.execute("SELECT student_id, name, date, time FROM attendance WHERE date=?", (date,))
    records = cursor.fetchall()
    
    for row in records:
        tv.insert('', 0, text=row[0], values=(row[1], row[2], row[3]))

    conn.close()

###########################################################################################

# Hàm truy vấn và hiển thị điểm danh theo ngày
def fetch_attendance_by_date(selected_date):
    conn = sqlite3.connect("students.db")
    cursor = conn.cursor()

    # Xóa dữ liệu cũ trong TreeView
    for row in tv.get_children():
        tv.delete(row)

    # Định dạng ngày
    selected_date_obj = datetime.datetime.strptime(selected_date, '%Y-%m-%d')
    formatted_date = selected_date_obj.strftime('%d-%m-%Y')

    # Lấy course_id nếu có chọn
    try:
        selected_course = course_var.get()
    except NameError:
        selected_course = ''

    if selected_course:
        course_id = selected_course.split(" - ")[0].strip()
        query = "SELECT student_id, name, date, time FROM attendance WHERE date = ? AND course_id = ? ORDER BY time DESC"
        params = (formatted_date, course_id)
    else:
        query = "SELECT student_id, name, date, time FROM attendance WHERE date = ? ORDER BY time DESC"
        params = (formatted_date,)

    try:
        cursor.execute(query, params)
        records = cursor.fetchall()
        if records:
            for row in records:
                tv.insert('', 'end', text=row[0], values=(row[1], row[2], row[3]))
    except sqlite3.OperationalError:
        pass

    conn.close()

###########################################################################################

def export_to_excel(selected_date):
    conn = sqlite3.connect("students.db")
    cursor = conn.cursor()

    # Chuyển đổi selected_date thành định dạng '%d-%m-%Y'
    selected_date_obj = datetime.datetime.strptime(selected_date, '%Y-%m-%d')
    formatted_date = selected_date_obj.strftime('%d-%m-%Y')

    try:
        # Lấy môn học đang chọn (nếu có)
        try:
            selected_course = course_var.get()
        except NameError:
            selected_course = ''

        if selected_course:
            course_id = selected_course.split(" - ")[0].strip()
            cursor.execute(
                "SELECT student_id, name, date, time FROM attendance WHERE date = ? AND course_id = ?",
                (formatted_date, course_id)
            )
        else:
            cursor.execute(
                "SELECT student_id, name, date, time FROM attendance WHERE date = ?",
                (formatted_date,)
            )

        records = cursor.fetchall()

        # Nếu có dữ liệu, xuất ra file Excel
        if records:
            # Tạo tên file mặc định
            if selected_course:
                safe_course_name = selected_course.replace(" ", "_").replace("-", "_")
                file_name = f"attendance_{safe_course_name}_{formatted_date}.xlsx"
            else:
                file_name = f"attendance_{formatted_date}.xlsx"

            # Mở hộp thoại lưu file
            file_path = filedialog.asksaveasfilename(
                defaultextension=".xlsx",
                filetypes=[("Excel files", "*.xlsx")],
                initialfile=file_name
            )

            if file_path:
                # Tạo workbook và sheet
                wb = openpyxl.Workbook()
                sheet = wb.active
                sheet.title = "Điểm danh"

                # Tiêu đề cột
                sheet.append(['Mã sinh viên', 'Họ tên', 'Ngày', 'Giờ'])

                # Thêm dữ liệu
                for row in records:
                    sheet.append([row[0], row[1], row[2], row[3]])

                # Lưu file
                wb.save(file_path)
                mess.showinfo("Thành công", f"Đã xuất file Excel:\n{file_path}")
        else:
            mess.showinfo("Thông báo", "Không có dữ liệu để xuất.")

    except sqlite3.OperationalError:
        mess.showerror("Lỗi", "Không thể truy vấn cơ sở dữ liệu.")

    finally:
        conn.close()


###########################################################################################
    
global key
key = ''

ts = time.time()
date = datetime.datetime.fromtimestamp(ts).strftime('%d-%m-%Y')
day,month,year=date.split("-")

mont = {
    '01': '01',
    '02': '02',
    '03': '03',
    '04': '04',
    '05': '05',
    '06': '06',
    '07': '07',
    '08': '08',
    '09': '09',
    '10': '10',
    '11': '11',
    '12': '12'
}

######################################## GUI FRONT-END ###########################################

window = tk.Tk()
window.geometry("1280x720")
window.resizable(True,False)
window.title("Hệ thống điểm danh sinh viên")
window.configure(background='#2d420a')

frame1 = tk.Frame(window, bg="#c79cff")
frame1.place(relx=0.11, rely=0.17, relwidth=0.39, relheight=0.80)

frame2 = tk.Frame(window, bg="#c79cff")
frame2.place(relx=0.51, rely=0.17, relwidth=0.38, relheight=0.80)

message3 = tk.Label(window, text="Hệ Thống Điểm Danh Sinh Viên" ,fg="white",bg="#2d420a" ,width=55 ,height=1,font=('Time New Roman', 29, ' bold '))
message3.place(x=10, y=10)

frame3 = tk.Frame(window, bg="#c4c6ce")
frame3.place(relx=0.54, rely=0.09, relwidth=0.09, relheight=0.07)

frame4 = tk.Frame(window, bg="#c4c6ce")
frame4.place(relx=0.38, rely=0.09, relwidth=0.16, relheight=0.07)

datef = tk.Label(frame4, text = day+"-"+mont[month]+"-"+year+"   |", fg="#ff61e5",bg="#2d420a" ,width=100 ,height=1,font=('Time New Roman', 20, ' bold '))
datef.pack(fill='both',expand=1)

clock = tk.Label(frame3,fg="#ff61e5",bg="#2d420a" ,width=55 ,height=1,font=('Time New Roman', 20, ' bold '))
clock.pack(fill='both',expand=1)
tick()

head2 = tk.Label(frame2, text="                       Màn Hình Đăng Ký                       ", fg="black",bg="#00fcca" ,font=('Time New Roman', 17, ' bold ') )
head2.grid(row=0,column=0)

head1 = tk.Label(frame1, text="                       Màn Hình Điểm Danh                       ", fg="black",bg="#00fcca" ,font=('Time New Roman', 17, ' bold ') )
head1.place(x=0,y=0)

lbl = tk.Label(frame2, text="Mã số sinh viên",width=20  ,height=1  ,fg="black"  ,bg="#c79cff" ,font=('Time New Roman', 17, ' bold ') )
lbl.place(x=80, y=55)

txt = tk.Entry(frame2,width=32 ,fg="black",font=('Time New Roman', 15, ' bold '))
txt.place(x=30, y=88)

lbl2 = tk.Label(frame2, text="Họ và tên",width=20  ,fg="black"  ,bg="#c79cff" ,font=('Time New Roman', 17, ' bold '))
lbl2.place(x=80, y=140)

txt2 = tk.Entry(frame2,width=32 ,fg="black",font=('Time New Roman', 15, ' bold ')  )
txt2.place(x=30, y=173)

message1 = tk.Label(frame2, text="1)Chụp ảnh  >>>  2)Lưu thông tin" ,bg="#c79cff" ,fg="black"  ,width=39 ,height=1, activebackground = "#3ffc00" ,font=('Time New Roman', 15, ' bold '))
message1.place(x=7, y=230)

message = tk.Label(frame2, text="" ,bg="#c79cff" ,fg="black"  ,width=39,height=1, activebackground = "#3ffc00" ,font=('Time New Roman', 16, ' bold '))
message.place(x=7, y=450)

conn = sqlite3.connect("students.db")
cursor = conn.cursor()

try:
    cursor.execute("SELECT COUNT(*) FROM students")
    res = cursor.fetchone()[0]  # Lấy số lượng dòng trong bảng students
except sqlite3.OperationalError:
    res = 0  # Nếu bảng không tồn tại, đặt res = 0

conn.close()

message.configure(text=f'Số sinh viên đã đăng ký: {res}')


##################### MENUBAR #################################

menubar = tk.Menu(window,relief='ridge')
filemenu = tk.Menu(menubar,tearoff=0)
filemenu.add_command(label='Đổi mật khẩu', command = change_pass)
filemenu.add_command(label='Liên hệ', command = contact)
filemenu.add_command(label='Thoát',command = window.destroy)
menubar.add_cascade(label='Trợ giúp',font=('Time New Roman', 29, ' bold '),menu=filemenu)

################## TREEVIEW ATTENDANCE TABLE ####################
# Tạo phần chọn ngày & nút thống kê
lbl_date = tk.Label(frame1, text="Chọn ngày:", font=('Time New Roman', 12, 'bold'), bg="#c79cff")
lbl_date.place(x=30, y=112)

date_entry = DateEntry(frame1, width=12, background='darkblue', foreground='white', borderwidth=2, date_pattern='yyyy-MM-dd')
date_entry.place(x=125, y=115)

btn_stat = tk.Button(frame1, text="Thống kê", command=lambda: fetch_attendance_by_date(date_entry.get()), bg="#ff7221", font=('Time New Roman', 12, 'bold'), width=10, height=1)
btn_stat.place(x=225, y=109)

# Thêm nút xuất Excel
btn_export = tk.Button(frame1, text="Xuất Excel", command=lambda: export_to_excel(date_entry.get()), bg="#ff7221", font=('Time New Roman', 12, 'bold'), width=10, height=1)
btn_export.place(x=340, y=109)

tv= ttk.Treeview(frame1,height =13,columns = ('name','date','time'))
tv.column('#0',width=82)
tv.column('name',width=130)
tv.column('date',width=133)
tv.column('time',width=133)
tv.grid(row=2,column=0,padx=(0,0),pady=(150,0),columnspan=4)
tv.heading('#0',text ='MSSV')
tv.heading('name',text ='Họ và tên')
tv.heading('date',text ='Ngày')
tv.heading('time',text ='Giờ')

# Hiển thị dữ liệu điểm danh theo ngày hiện tại khi mở ứng dụng
fetch_attendance_by_date(datetime.datetime.today().strftime('%Y-%m-%d'))

###################### SCROLLBAR ################################

scroll=ttk.Scrollbar(frame1,orient='vertical',command=tv.yview)
scroll.grid(row=2,column=4,padx=(0,100),pady=(150,0),sticky='ns')
tv.configure(yscrollcommand=scroll.set)

###################### BUTTONS ##################################

clearButton = tk.Button(frame2, text="Xóa", command=clear  ,fg="black"  ,bg="#ff7221"  ,width=11 ,activebackground = "white" ,font=('Time New Roman', 11, ' bold '))
clearButton.place(x=335, y=86)
clearButton2 = tk.Button(frame2, text="Xóa", command=clear2  ,fg="black"  ,bg="#ff7221"  ,width=11 , activebackground = "white" ,font=('Time New Roman', 11, ' bold '))
clearButton2.place(x=335, y=172)    
takeImg = tk.Button(frame2, text="Chụp ảnh", command=TakeImages  ,fg="white"  ,bg="#6d00fc"  ,width=34  ,height=1, activebackground = "white" ,font=('Time New Roman', 15, ' bold '))
takeImg.place(x=30, y=300)
trainImg = tk.Button(frame2, text="Lưu thông tin", command=TrainImages ,fg="white"  ,bg="#6d00fc"  ,width=34  ,height=1, activebackground = "white" ,font=('Time New Roman', 15, ' bold '))
trainImg.place(x=30, y=340)
infoStd = tk.Button(frame2, text="Thông tin sinh viên", command=psw ,fg="white"  ,bg="#6d00fc"  ,width=34  ,height=1, activebackground = "white" ,font=('Time New Roman', 15, ' bold '))
infoStd.place(x=30, y=380)
trackImg = tk.Button(frame1, text="Điểm danh", command=TrackImages  ,fg="black"  ,bg="#3ffc00"  ,width=35  ,height=1, activebackground = "white" ,font=('Time New Roman', 15, ' bold '))
trackImg.place(x=30,y=50)
# Label chọn môn
tk.Label(frame1, text="Môn điểm danh:", font=('Time New Roman', 12, 'bold'), bg="#c79cff").place(x=30, y=450)

# Biến và combobox để chọn môn
course_var = tk.StringVar()
course_dropdown = ttk.Combobox(frame1, textvariable=course_var, width=28, state='readonly')
course_dropdown.place(x=160, y=452)

manageCourseBtn = tk.Button(frame1, text="Quản lý môn học", command=open_course_window,
                            fg="black", bg="#ffd166", width=35, height=1, font=('Time New Roman', 15, ' bold '))
manageCourseBtn.place(x=30, y=475)

quitWindow = tk.Button(frame1, text="Thoát", command=window.destroy  ,fg="black"  ,bg="#eb4600"  ,width=35 ,height=1, activebackground = "white" ,font=('Time New Roman', 15, ' bold '))
quitWindow.place(x=30, y=520)

##################### END ######################################

window.configure(menu=menubar)
create_course_table()
load_courses_to_dropdown()
window.mainloop()

####################################################################################################
