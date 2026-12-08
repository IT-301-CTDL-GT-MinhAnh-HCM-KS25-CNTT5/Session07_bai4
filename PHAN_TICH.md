# Phân tích và thiết kế: lộ trình Ahamove

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| 1. Xem lộ trình | Không có | Các điểm dừng có số thứ tự, nối bằng ` -> ` | Lộ trình rỗng: `Chưa có điểm dừng.` |
| 2. Chèn điểm dừng | Vị trí (số nguyên), tên điểm (chuỗi) | Chèn tên vào vị trí 1..n+1; in `Đã chèn vào vị trí <i> (dịch <k> điểm).` | Vị trí sai: `Lỗi: Vị trí phải từ 1 đến <n+1>`; không phải số nguyên: `Lỗi: Vị trí phải là số nguyên`; tên sai: `Lỗi: Tên điểm dừng phải có từ 1 đến 40 ký tự` |
| 3. Xóa điểm dừng | Vị trí (số nguyên) | Xóa điểm tại vị trí 1..n; in tên điểm và số điểm dịch | Lộ trình rỗng hoặc vị trí sai: `Lỗi: Vị trí phải từ 1 đến <n>`; không phải số nguyên: `Lỗi: Vị trí phải là số nguyên` |
| 4.1 Đảo ngược | Không có | Đảo lộ trình tại chỗ, in số lần đổi chỗ | Rỗng: 0 lần; một điểm: 0 lần |
| 4.2 Xoay lộ trình | k (số nguyên từ 1 đến n) | Đưa điểm thứ k lên đầu, giữ thứ tự các điểm còn lại; in số lần đổi chỗ | k sai: `Lỗi: Vị trí phải từ 1 đến <n>`; không phải số nguyên: `Lỗi: Vị trí phải là số nguyên` |
| 5. Thoát | Lựa chọn menu | `Chúc tài xế giao hàng thuận lợi!` | Menu phụ sai: `Lựa chọn không hợp lệ.`; menu chính sai: `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.` |

## 2. Luồng chương trình

1. Tạo lộ trình ban đầu bằng `make_route()`.
2. Lặp menu chính cho đến khi chọn 5.
3. Chọn 1 để in lộ trình; chọn 2 để đọc vị trí và tên rồi gọi `insert_stop`; chọn 3 để đọc vị trí rồi gọi `remove_stop`.
4. Chọn 4 để mở menu phụ: lựa chọn 1 gọi `reverse_route`, lựa chọn 2 đọc k rồi gọi `rotate_route`.
5. Các hàm nghiệp vụ báo lỗi bằng `ValueError`; menu bắt lỗi, in `Lỗi: ...` và tiếp tục chạy.

## 3. Số điểm phải dịch

Với lộ trình có n điểm, chèn tại vị trí i phải dịch các điểm từ i đến n sang phải; xóa tại vị trí i phải dịch các điểm từ i+1 đến n sang trái.

| Thao tác | Vị trí 1 | Giữa | Cuối | Big-O |
|---|---:|---:|---:|---|
| Chèn | n điểm | n-i+1 điểm (tùy vị trí i) | 0 điểm | O(n) |
| Xóa | n-1 điểm | n-i điểm (tùy vị trí i) | 0 điểm | O(n) |

## 4. Xoay bằng ba lần đảo

Lộ trình mẫu: `[Kho Quận 1, Chợ Bến Thành, Nhà thờ Đức Bà, Landmark 81, Thảo Điền]`, k = 3.

| Bước | Lộ trình sau bước |
|---|---|
| Ban đầu | Kho Quận 1, Chợ Bến Thành, Nhà thờ Đức Bà, Landmark 81, Thảo Điền |
| Đảo đoạn đầu (hai điểm trước k) | Chợ Bến Thành, Kho Quận 1, Nhà thờ Đức Bà, Landmark 81, Thảo Điền |
| Đảo đoạn sau (từ điểm k đến cuối) | Chợ Bến Thành, Kho Quận 1, Thảo Điền, Landmark 81, Nhà thờ Đức Bà |
| Đảo cả list | Nhà thờ Đức Bà, Landmark 81, Thảo Điền, Kho Quận 1, Chợ Bến Thành |

Ba lần đảo lần lượt đảo thứ tự bên trong hai nhóm và sau đó đảo thứ tự hai nhóm, nên nhóm bắt đầu từ k được đưa lên trước, còn thứ tự bên trong mỗi nhóm trở lại đúng như ban đầu.

Số lần đổi chỗ là `floor((k-1)/2) + floor((n-k+1)/2) + floor(n/2)`. Với n=5, k=3: `1 + 1 + 2 = 4` lần. Thời gian O(n), bộ nhớ phụ O(1), vì chỉ dùng hai chỉ số và hoán đổi trực tiếp; cách cắt lát tạo list mới nên cần O(n) bộ nhớ phụ.
