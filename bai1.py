from fastapi import FastAPI
app = FastAPI()
# Khi một client (Frontend/Tester) gửi một HTTP GET request đến endpoint /getStudents.
# FastAPI định tuyến (route) request này đến hàm xử lý get_students().
# Bên trong hàm, danh sách Python students = ["An", "Binh", "Cuong"] bị ép kiểu sang chuỗi bằng hàm str(students).
# Chuỗi này tiếp tục được cộng (concat) với chuỗi "Danh sach sinh vien: ".

students = ["An", "Binh", "Cuong"]
@app.get("/students")
def get_students():
    # Trả về trực tiếp list hoặc dict, FastAPI sẽ tự động convert sang JSON Array
    return students