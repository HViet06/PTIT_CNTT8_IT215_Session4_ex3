"""
1. Input của bài toán
API nhận hai Query Parameters:
- keyword (không bắt buộc): tìm kiếm sản phẩm theo tên.
- max_price (không bắt buộc): lọc sản phẩm theo giá tối đa.

2. Output mong muốn
Trả về danh sách sản phẩm theo điều kiện tìm kiếm và lọc. Nếu max_price < 0 thì trả về thông báo lỗi.

3. Giải pháp xử lý
- Kiểm tra max_price.
- Lọc theo keyword nếu có.
- Lọc theo max_price nếu có.
- Trả về danh sách sản phẩm phù hợp.

4. Các bước xử lý
Bước 1: Khởi tạo API GET /products
Bước 2: Nhận keyword và max_price từ Query Parameters
Bước 3: Kiểm tra max_price có hợp lệ hay không
Bước 4: Lọc dữ liệu theo keyword và max_price
Bước 5: Trả về kết quả
"""
from fastapi import FastAPI, Query, HTTPException
app = FastAPI()

products = [
    {"id": 1, "name": "Laptop", "price": 15000000},
    {"id": 2, "name": "Mouse", "price": 200000},
    {"id": 3, "name": "Keyboard", "price": 500000},
    {"id": 4, "name": "Monitor", "price": 3000000}
]

@app.get("/products")
def get_products(
    keyword: str = Query(default=None),
    max_price: float = Query(default=None)
):
    if max_price is not None and max_price < 0:
        raise HTTPException(
            status_code=400,
            detail="max_price không được âm"
        )
    result = products
    if keyword is not None:
        result = [
            product for product in result
            if keyword.lower() in product["name"].lower()
        ]
    if max_price is not None:
        result = [
            product for product in result
            if product["price"] <= max_price
        ]
    return result