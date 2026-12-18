
# Phân tích và thiết kế: đơn thuốc An Khang

## 1. Input / Output

| Chức năng | Input | Output khi thành công | Trường hợp lỗi |
|---|---|---|---|
| 1. Tạo đơn | Số điện thoại, danh sách thuốc | Mã đơn mới DTxxxx | Số điện thoại sai; dòng thuốc sai dạng; thuốc bị lặp |
| 2. Tra cứu theo khách - mục 1 | Số điện thoại | Danh sách mã đơn theo thứ tự tạo | Khách chưa có đơn |
| 2. Tra cứu theo khách - mục 2 | Số điện thoại | Thuốc mua nhiều nhất và tổng số lượng | Khách chưa có đơn |
| 3. Hủy đơn | Mã đơn | Số điện thoại của khách có đơn bị hủy | Không có đơn |
| 4. Thoát | Lựa chọn 4 | In số đơn hiện có và kết thúc | Không có |

### Các trường hợp kiểm tra đặc biệt

**Bẫy 1 - Thuốc lặp khác kiểu chữ**

Input:

```text
PARA x1, VITC x2, para x3
```

Kết quả:

```text
Thuốc lặp trong đơn: PARA
```

Mã thuốc được chuyển thành chữ hoa trước khi kiểm tra trùng.

**Bẫy 2 - Dòng thuốc sai dạng**

Các trường hợp:
- Thiếu ký tự x.
- Số lượng bằng 0.
- Số lượng lớn hơn 10.
- Mã thuốc ngắn hơn 2 ký tự.
- Mã thuốc dài hơn 8 ký tự.
- Mã chứa ký tự đặc biệt.
- Có dòng thuốc rỗng giữa hai dấu phẩy.

Kết quả:

```text
Dòng thuốc sai dạng: <phần sai>
```

**Bẫy 3 - Mã đơn liên tục**

- Chỉ tạo mã đơn sau khi kiểm tra số điện thoại và danh sách thuốc.
- Nếu dữ liệu sai, không tăng biến next.
- Đơn hợp lệ tiếp theo vẫn nhận mã liền sau.

**Bẫy 4 - Hủy hết đơn của khách**

- Khi hủy đơn, xóa mã khỏi orders.
- Xóa mã đơn khỏi danh sách by_phone.
- Nếu khách không còn đơn, xóa key của khách trong by_phone.
- Tra cứu lại khách đó báo:

```text
Khách <số> chưa có đơn
```

- Hủy lại đơn đã hủy báo:

```text
Không có đơn <MÃ>
```

**Bẫy 5 - Dữ liệu lớn**

- Lưu đơn theo mã đơn bằng dict.
- Lưu danh sách mã đơn theo số điện thoại bằng dict.
- Khi tra cứu chỉ duyệt các đơn của khách cần tìm, không duyệt toàn bộ 30.000 đơn.

## 2. Luồng chương trình

### Bước 1: Khởi tạo

Gọi make_book() để tạo sổ đơn gồm:

- orders: lưu thông tin đơn theo mã đơn.
- by_phone: lưu danh sách mã đơn theo số điện thoại.
- next: số thứ tự của đơn tiếp theo.

### Bước 2: Tạo đơn

1. Nhập số điện thoại.
2. Bỏ khoảng trắng.
3. Kiểm tra số điện thoại có đúng 10 chữ số và bắt đầu bằng 0.
4. Nhập danh sách thuốc.
5. Tách danh sách thuốc theo dấu phẩy.
6. Kiểm tra định dạng mã thuốc và số lượng.
7. Chuyển mã thuốc thành chữ hoa.
8. Kiểm tra thuốc có bị lặp không.
9. Nếu tất cả hợp lệ, tạo mã đơn.
10. Lưu đơn vào orders và mã đơn vào by_phone.
11. Tăng next.

Nếu có lỗi ở bất kỳ bước kiểm tra nào thì dừng thao tác tạo đơn và không tăng next.

### Bước 3: Tra cứu theo khách

1. Nhập số điện thoại.
2. Chuẩn hóa và kiểm tra số điện thoại.
3. Tìm danh sách mã đơn trong by_phone.
4. Nếu không có đơn thì báo lỗi.
5. Hiển thị menu phụ.

Nếu chọn 1:
- In danh sách mã đơn theo thứ tự tạo.

Nếu chọn 2:
- Duyệt các đơn của khách.
- Cộng số lượng từng loại thuốc.
- Tìm thuốc có tổng số lượng lớn nhất.
- Nếu bằng nhau, giữ thuốc xuất hiện trước.

### Bước 4: Hủy đơn

1. Nhập mã đơn.
2. Chuẩn hóa mã đơn thành chữ hoa.
3. Kiểm tra mã đơn có tồn tại trong orders.
4. Lấy số điện thoại của khách.
5. Xóa đơn khỏi orders.
6. Xóa mã đơn khỏi by_phone.
7. Nếu khách không còn đơn, xóa khách khỏi by_phone.

### Bước 5: Thoát

- In số lượng đơn hiện có.
- Kết thúc vòng lặp menu.

### Mã giả

```text
Bắt đầu
    Tạo sổ đơn bằng make_book()

    Lặp:
        Hiển thị menu
        Nhập lựa chọn

        Nếu chọn 1:
            Nhập số điện thoại
            Nhập danh sách thuốc
            Kiểm tra dữ liệu
            Nếu hợp lệ:
                Tạo mã đơn
                Lưu đơn vào hai dict

        Nếu chọn 2:
            Nhập số điện thoại
            Kiểm tra khách có đơn
            Hiển thị menu phụ

            Nếu chọn 1:
                In danh sách mã đơn

            Nếu chọn 2:
                Tính tổng số lượng từng thuốc
                In thuốc mua nhiều nhất

        Nếu chọn 3:
            Nhập mã đơn
            Kiểm tra mã đơn
            Xóa đơn khỏi hai dict

        Nếu chọn 4:
            In số đơn hiện có
            Thoát

        Nếu có lỗi:
            In thông báo lỗi
            Tiếp tục vòng lặp

Kết thúc
```

## 3. Hai dict sau từng thao tác

### Dữ liệu ban đầu

Hàm make_book() tạo 3 đơn:

- DT0001: khách 0912345678 mua PARA x2, VITC x1.
- DT0002: khách 0987654321 mua AMOX x1.
- DT0003: khách 0912345678 mua VITC x3.

Hai dict ban đầu:

**orders**

```python
{
    "DT0001": {
        "phone": "0912345678",
        "items": [("PARA", 2), ("VITC", 1)]
    },
    "DT0002": {
        "phone": "0987654321",
        "items": [("AMOX", 1)]
    },
    "DT0003": {
        "phone": "0912345678",
        "items": [("VITC", 3)]
    }
}
```

**by_phone**

```python
{
    "0912345678": ["DT0001", "DT0003"],
    "0987654321": ["DT0002"]
}
```

**next = 4**

### Sau thao tác 1: Tra cứu danh sách đơn của 0912345678

Kết quả:

```text
Các đơn: DT0001, DT0003
```

Hai dict không thay đổi.

### Sau thao tác 2: Tra thuốc mua nhiều nhất của 0912345678

Tính tổng:

| Thuốc | Số lượng |
|---|---:|
| PARA | 2 |
| VITC | 4 |

Kết quả:

```text
Mua nhiều nhất: VITC (4)
```

Hai dict không thay đổi.

### Sau thao tác 3: Tạo đơn sai cho 0987654321

Input:

```text
PARA x1, VITC x2, para x3
```

Kết quả:

```text
Lỗi: Thuốc lặp trong đơn: PARA
```

Hai dict không thay đổi. next vẫn bằng 4.

### Sau thao tác 4: Tạo đơn sai cho 0987654321

Input:

```text
AMOX 2
```

Kết quả:

```text
Lỗi: Dòng thuốc sai dạng: AMOX 2
```

Hai dict không thay đổi. next vẫn bằng 4.

### Tổng hợp sau các thao tác trên

| Thao tác | orders | by_phone |
|---|---|---|
| Ban đầu | DT0001, DT0002, DT0003 | 0912345678: DT0001, DT0003; 0987654321: DT0002 |
| Tra cứu lần 1 | Không đổi | Không đổi |
| Tra cứu lần 2 | Không đổi | Không đổi |
| Tạo đơn lỗi lần 1 | Không đổi | Không đổi |
| Tạo đơn lỗi lần 2 | Không đổi | Không đổi |

next vẫn bằng 4.

## 4. Thời điểm tạo mã đơn; Big-O tra theo khách

### Vì sao tạo mã đơn sau khi kiểm tra dữ liệu?

Nếu cấp mã đơn trước khi kiểm tra:
- Đơn sai vẫn có thể làm tăng số thứ tự.
- Mã đơn bị bỏ trống.
- Mã đơn không còn liên tục.
- Dữ liệu trong hệ thống khó kiểm soát.

Ví dụ:

```text
DT0001: Đơn hợp lệ
DT0002: Đơn lỗi
DT0003: Đơn hợp lệ
```

Cách đúng là kiểm tra toàn bộ dữ liệu trước, chỉ khi hợp lệ mới tạo mã và tăng next.

Khi đó:

```text
DT0001: Đơn hợp lệ
Đơn lỗi: Không cấp mã
DT0002: Đơn hợp lệ tiếp theo
```

### Độ phức tạp khi tra cứu

**Sử dụng dict by_phone**

```python
order_codes = book["by_phone"][phone]
```

- Tra cứu số điện thoại trung bình: O(1).
- Lấy danh sách mã đơn của khách: O(1) để truy cập dict.
- Duyệt các đơn của khách: O(k), với k là số đơn của khách đó.

**Nếu sử dụng list toàn bộ đơn**

- Phải duyệt lần lượt các đơn.
- Mỗi lần tra cứu có độ phức tạp O(n), với n là tổng số đơn.

### So sánh với dữ liệu lớn

Với 30.000 đơn và 3.000 lần tra cứu:

Nếu dùng list:

```text
30.000 x 3.000 = 90.000.000
```

Có thể phải kiểm tra khoảng 90 triệu đơn trong trường hợp xấu nhất.

Nếu dùng dict:

- Tra cứu key trung bình O(1).
- Chỉ duyệt những đơn thuộc khách cần tra.
- Không phải quét toàn bộ 30.000 đơn.

**Kết luận:**

Sử dụng hai dict giúp tìm kiếm và quản lý đơn hiệu quả hơn. Đặc biệt, by_phone cho phép tra cứu đơn theo khách nhanh chóng, đáp ứng yêu cầu dữ liệu lớn.
