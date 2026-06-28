""" 
Phân tích:
1. Trace luồng xử lí:
client -> GET /getStudents ->FastAPI gọi hàm get_students() -> Trả về chuỗi-> Frontend nhận string thay vì JSON Array -> Không xử lý được dữ liệu dạng danh sách
2. str(students) biến list thành chuỗi, không đúng định dạng JSON nên frontend không xử lý được
3. /getStudents dùng động từ và camel case, nên đổi thành GET /students 

"""
from fastapi import FastAPI
app = FastAPI()
students = ["An", "Binh", "Cuong"]
@app.get("/students")
def get_students():
    return students
"""  """
