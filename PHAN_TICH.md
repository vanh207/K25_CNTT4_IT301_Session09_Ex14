# Phân tích và thiết kế: đỉnh số đơn theo khung

## 1. Input / Output

| Hàm | Đầu vào (kiểu dữ liệu) | Trả về khi hợp lệ | Trả về trong các bẫy |
|---|---|---|---|
| `window_max_v1(orders, k)` | `orders`: list số thực/nguyên; `k`: số nguyên | List đỉnh của từng khung `k` phút | `k <= 0` hoặc `k > len(orders)` (kể cả dữ liệu rỗng) trả `[]`; không thay đổi `orders` |
| `window_max_v2(orders, k)` | `orders`: list số thực/nguyên; `k`: số nguyên | Cùng list kết quả với giải pháp 1 | Cùng quy tắc `[]` với giải pháp 1; không thay đổi `orders` |
| `peak_message(orders, k)` | `orders`: list số thực/nguyên; `k`: số nguyên | Chuỗi mô tả đỉnh cao nhất, khung bắt đầu sớm nhất và đỉnh thấp nhất | `k <= 0` báo độ dài phải lớn hơn 0; `k > len(orders)` hoặc rỗng báo chưa đủ dữ liệu |

## 2. Giải pháp 1

### Ý tưởng
Mỗi khung được xem là một lát dữ liệu liên tiếp. Với từng khung bắt đầu ở `start`, duyệt qua `k` phần tử để tìm phần tử lớn nhất. Đây là cách quét lại dữ liệu cũ và không dùng cấu trúc phụ.

### Minh họa
Dãy `12, 30, 25, 8, 41, 19, 7, 33, 33, 10`, `k = 3`: khung `[12,30,25]` cho `30`, `[30,25,8]` cho `30`, `[25,8,41]` cho `41`, tiếp tục cho tới `[33,33,10]` bằng `33`. Kết quả: `[30,30,41,41,41,33,33,33]`.

### Mã giả
```text
neu k <= 0 hoac k > length(orders): tra ve []
ket_qua = []
for start from 0 to length(orders)-k:
    dinh = orders[start]
    for i from start+1 to start+k-1:
        if orders[i] > dinh:
            dinh = orders[i]
    ket_qua.append(dinh)
tra ve ket_qua
```

## 3. Giải pháp 2

### Ý tưởng
Dùng deque đơn điệu giảm, lưu chỉ số. Khi thêm một phút mới, xóa khỏi cuối những phút nhỏ hơn hoặc bằng phút mới; phần tử đầu deque luôn là đỉnh còn nằm trong khung. Khi chỉ số đầu ra khỏi khung, xóa nó ở đầu.

### Minh họa
Dãy ví dụ `k = 3`: deque lưu các chỉ số còn khả năng là đỉnh theo thứ tự giảm. Khi gặp `41`, các số nhỏ hơn phía sau bị loại; vì vậy khi khung trượt, đỉnh mới được lấy từ đầu deque ngay, không quét lại cả khung.

### Mã giả
```text
neu k <= 0 hoac k > length(orders): tra ve []
deque_index = deque rong
ket_qua = []
for i, value in enumerate(orders):
    while deque_index khong rong va orders[cuoi(deque_index)] <= value:
        pop cuoi deque_index
    push i vao cuoi deque_index
    left = i-k+1
    if deque_index[0] < left:
        pop dau deque_index
    if left >= 0:
        ket_qua.append(orders[deque_index[0]])
tra ve ket_qua
```

## 4. Đo thời gian và số thao tác

Số đo lấy trung bình 3 lần `timeit`, dãy 43.200 phút với công thức `(m*37)%211`.

| Kích thước | Giải pháp 1 (giây) | Giải pháp 2 (giây) | Số phép so sánh GP1 | Số phép so sánh GP2 (giới hạn) |
|---|---:|---:|---:|---:|
| n = 43.200, k = 60 | 0.074270 | 0.009767 | 2.545.319 | khoảng 129.600 |
| n = 43.200, k = 300 | 0.334986 | 0.009658 | 12.827.399 | khoảng 129.600 |
| n = 43.200, k = 600 | 0.706111 | 0.021433 | 25.517.999 | khoảng 129.600 |

GP1 có `(n-k+1)*(k-1)` phép so sánh giá trị trong vòng lặp. GP2 có tối đa `n` phép so sánh `<=` ở cuối deque cộng tối đa `n` phép kiểm tra rời khung, nên về lý thuyết chỉ cần khoảng `2n` so sánh và mỗi chỉ số được thêm/xóa nhiều nhất một lần.

Phiên bản Python và máy đo:

- Python: 3.13.14
- Hệ điều hành: Windows 11, build 26300
- CPU: Intel Core i5-11400H @ 2.70 GHz

## 5. So sánh

| Tiêu chí | Giải pháp 1 | Giải pháp 2 |
|---|---|---|
| Thời gian (Big-O) | O(n*k) | O(n) |
| Bộ nhớ phụ (Big-O) | O(n) cho kết quả | O(k) cho deque và O(n) cho kết quả |
| Kết quả đo | chậm rõ rệt khi k tăng: 0.706s với k = 600 | khoảng 0.010-0.021s, nhanh hơn đáng kể |
| Dễ đọc, dễ bảo trì | đơn giản, trực tiếp, ít khái niệm | cần hiểu deque đơn điệu nhưng mã ngắn và có comment ý tưởng |
| Phù hợp với bối cảnh | không phù hợp khi k = 600 và n lớn | phù hợp: xử lý trượt từng phút và luôn lấy đỉnh từ đầu deque |

### Giải pháp được chọn
Chọn giải pháp 2 cho `peak_message`. Bảng đo cho thấy thời gian O(n) ổn định hơn O(n*k); dãy tháng 43.200 phút có k = 600 được xử lý trong khoảng 0.021 giây. Dữ liệu lớn cũng chỉ giữ tối đa k chỉ số trong deque, còn kết quả bắt buộc vẫn cần O(n).

## 6. Chạy tay

Dãy `12,30,25,8,41,19,7,33,33,10`, `k=3`.

| Phút | GP1: khung và đỉnh | GP2: deque chỉ số sau khi xử lý |
|---|---|---|
| 0:12 | khung `[12]` chưa đủ | `[0]` |
| 1:30 | `[12,30]` chưa đủ | `[1]` |
| 2:25 | `[12,30,25] -> 30` | `[1,2]`; kết quả `30` |
| 3:8 | `[30,25,8] -> 30` | `[1,2,3]`; kết quả `30` |
| 4:41 | `[25,8,41] -> 41` | `[4]`; kết quả `41` |
| 5:19 | `[8,41,19] -> 41` | `[4,5]`; kết quả `41` |
| 6:7 | `[41,19,7] -> 41` | `[4,5,6]`; kết quả `41` |
| 7:33 | `[19,7,33] -> 33` | `[7]`; kết quả `33` |
| 8:33 | `[7,33,33] -> 33` | `[7,8]`; kết quả `33` |
| 9:10 | `[33,33,10] -> 33` | `[7,8,9]`; kết quả `33` |

- Số phép so sánh của GP1: có 8 khung, mỗi khung dùng tối đa 2 phép so sánh nên tổng `16` phép so sánh.
- Số phép so sánh GP2: 15 phép so sánh trong `while` khi loại phần tử và 10 phép kiểm tra chỉ số rời khung, tổng `25`; ngoài ra có thao tác thêm/xóa tham chiếu deque tổng cộng tách rời nhưng số mỗi chỉ số thêm/xóa tối đa một lần.
