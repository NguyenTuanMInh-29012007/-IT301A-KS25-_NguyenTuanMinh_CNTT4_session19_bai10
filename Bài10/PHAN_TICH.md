# Phân tích và thiết kế: bảng thi đua tài xế 

## 1. Input / Output


| Hàm            | Đầu vào (kiểu dữ liệu)      | Trả về khi hợp lệ                                                                                      | Trả về trong các bẫy                                                                                                                  |
| --------------- | --------------------------------- | ---------------------------------------------------------------------------------------------------------- | ----------------------------------------------------------------------------------------------------------------------------------------- |
| `valid_drivers` | list tuple (str, str, int, float) | list bản ghi hợp lệ và list thông báo, giữ thứ tự ban đầu                                       | Điểm ngoài 0 đến 5 báo "Bỏ qua [mã]: điểm [x]", số chuyến âm báo "Bỏ qua [mã]: số chuyến [y]", kiểm tra điểm trước |
| `rank_drivers`  | list tuple, str                   | list mã tài xế đã xếp                                                                                | Quy tắc viết hoa, thừa khoảng trắng vẫn nhận, quy tắc sai báo "Quy tắc không hợp lệ: [quy tắc]"                             |
| `board`         | list tuple, str, int              | Tối đa k dòng "[stt]. [mã] [tên] [điểm] điểm, [chuyến] chuyến", sau đó là các dòng bỏ qua | Quy tắc sai trả list một dòng thông báo, k <= 0 không có dòng xếp hạng, k lớn hơn số tài xế thì lấy hết                |

## 2. Khóa cho quy tắc thi đua

Xếp một lượt với khóa gồm: đổi dấu điểm, đổi dấu số chuyến, rồi đến mã. Nhờ vậy điểm và số chuyến giảm dần, còn mã vẫn tăng dần. Đổi dấu được vì điểm và số chuyến 

## 3. Danh bạ bằng hai lượt


| Lượt | Khóa           | Thứ tự sau lượt                      |
| ------ | --------------- | ---------------------------------------- |
| 1      | Mã tăng dần  | TX098, TX117, TX150, TX204, TX221, TX309 |
| 2      | Tên giảm dần | TX221, TX150, TX204, TX309, TX117, TX098 |

Xếp mã trước, tên sau. Tên là chuỗi nên không đổi dấu được, người trùng tên giữ thứ tự mã nhờ sorted có tính ổn định. Nếu dùng reverse=True với khóa (tên, mã) thì ra TX221, TX204, TX150, TX309, TX117, TX098, sai vì hai tài xế tên Minh bị đảo mã

## 4. Giải thuật board và lưu đồ

**Giải thuật:**

* B1: Chuẩn hóa quy tắc, sai thì trả thông báo lỗi
* B2: Lọc danh sách hợp lệ và danh sách bỏ qua
* B3: Xếp hạng danh sách hợp lệ theo quy tắc
* B4: Lấy tối đa k tài xế đầu và ghép thành từng dòng
* B5: Nối các dòng bỏ qua vào cuối rồi trả kết quả

**Lưu đồ:** Bắt đầu rồi chuẩn hóa quy tắc , quy tắc hợp lệ? (sai: trả thông báo và kết thúc) đến lọc bản ghi lỗi , xếp hạng xong lấy tối đa k dòng , nối dòng bỏ qua , trả kết quả , kết thúc

## 5. Bộ dữ liệu thử


| Đầu vào                                               | Kết quả mong đợi                        | Kết quả chạy thật            |
| -------------------------------------------------------- | ------------------------------------------- | -------------------------------- |
| Thi đua, k = 4 (bẫy 1)                                 | TX098, TX117, TX150, TX204                  | Chưa chạy                      |
| Danh bạ (bẫy 2)                                        | TX221, TX150, TX204, TX309, TX117, TX098    | Đạt                            |
| Thêm TX999 (điểm 5.5) và TX888 (-2 chuyến) (bẫy 3) | 6 hợp lệ, 2 dòng bỏ qua                 | Đạt                            |
| Quy tắc "  THI ĐUA ", k = 2 (bẫy 4)                   | TX098, TX117 và dòng bỏ qua              | Chưa chạy                      |
| Quy tắc "doanh thu", k = 3 (bẫy 4)                     | Báo quy tắc không hợp lệ               | Đạt sau khi sửa lỗi gõ      |
| Thi đua, k = 0 và k = 99 (bẫy 4)                      | 1 dòng và 7 dòng                         | Đạt                            |
| 5000 tài xế, danh bạ (bẫy 5)                         | Dưới 1 giây, không đổi dữ liệu vào | Đạt (cần đo lại thời gian) |

## 6. Độ phức tạp

rank\_drivers (cả hai quy tắc) và board đều tốn thời gian O(n log n) do bước sắp xếp, bộ nhớ phụ O(n) cho các danh sách tạm. Danh bạ xếp hai lượt nhưng vẫn là O(n log n)
