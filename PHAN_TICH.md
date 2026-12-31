# Phân tích và thiết kế: nhập lô mã đơn Ahamove

Trong tài liệu này `201` là viết tắt của `AH000201`. Vị trí tính từ 1.

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| 1. Xem các mã | Không | Mỗi mã một dòng `<stt>. <mã>`, rồi `Có <n> mã` | Không |
| 2. Kiểm tra lô | Chuỗi các mã, cách nhau bởi dấu phẩy | `Lô <n> mã: không có mã lặp` hoặc `Lô <n> mã: mã thứ <j> lặp lại mã thứ <i> (<mã>)` | `Lỗi: Mã đơn không hợp lệ: <chuỗi>`, `Lỗi: Lô không có mã nào` |
| 3. Nhập lô | Chuỗi các mã, cách nhau bởi dấu phẩy | `Đã nhập <a> mã, bỏ <b> mã trùng`; nếu `b > 0` thêm `Mã bị bỏ: <các mã>` | Như chức năng 2, không nhập mã nào |
| 4. Tra một mã | Chuỗi một mã | `Mã <mã> ở vị trí <i>` hoặc `Chưa có mã <mã>` | `Lỗi: Mã đơn không hợp lệ: <chuỗi>` |
| 5. Thoát | Không | `Hệ thống có <n> mã. Tạm biệt!` | Không |
| Menu sai | Chuỗi khác `1`-`5` | Không | `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.` |

**Trong từng bẫy** (hệ thống đang có 5 mã mẫu):

| Bẫy | Input | Output |
|---|---|---|
| 1. Viết khác kiểu | Kiểm tra `AH000201, AH000202, ah000201` | `Lô 3 mã: mã thứ 3 lặp lại mã thứ 1 (AH000201)` |
| 2. Lần lặp đầu tiên | Kiểm tra lô `201, 202, 203, 202, 201` | `Lô 5 mã: mã thứ 4 lặp lại mã thứ 2 (AH000202)` |
| 3. Trùng hai kiểu | Nhập `AH000201, ah000105, AH000202, AH000201` | `Đã nhập 2 mã, bỏ 2 mã trùng`, `Mã bị bỏ: AH000105, AH000201` |
| 4. Lô có mã sai | Nhập `AH000301, AH12` | `Lỗi: Mã đơn không hợp lệ: AH12`, hệ thống vẫn 5 mã |
| 4. Lô rỗng | Nhập `,` | `Lỗi: Lô không có mã nào` |
| 5. Lô lớn | 200.000 mã | Cùng định dạng, xong trong 2 giây |

Phần rỗng giữa hai dấu phẩy được bỏ qua, không tính là một mã.

## 2. Luồng chương trình

```
stock ← make_stock(); known ← tập các mã trong stock; positions ← từ điển mã → vị trí
LẶP:
    in menu; choice ← nhập
    THỬ:
        "1": in từng mã trong stock, rồi in số mã
        "2": codes ← parse_batch(nhập); in kết quả first_duplicate(codes)
        "3": codes ← parse_batch(nhập)          (đọc và kiểm tra cả lô trước)
             (added, skipped) ← import_batch(stock, known, codes)
             ghi vị trí của các mã mới vào positions
             in số mã đã nhập, số mã bỏ, các mã bị bỏ (nếu có)
        "4": code ← normalize(nhập); in kết quả position_of(positions, code)
        "5": in "Hệ thống có <n> mã. Tạm biệt!", DỪNG
        khác: in "Lựa chọn không hợp lệ, ..."
    BẮT ValueError e: in "Lỗi: " + e, quay lại menu
```

`parse_batch` chuẩn hóa hết cả lô rồi `import_batch` mới bắt đầu ghi. Lô có một mã sai thì lỗi xảy ra trước khi `stock`, `known`, `positions` thay đổi.

## 3. Các bước, lưu đồ của first_duplicate; chạy tay

- **B1.** `first_seen` ← từ điển rỗng (mã → vị trí gặp lần đầu); `position` ← 1.
- **B2.** Nếu `position > n`: trả `None`, kết thúc.
- **B3.** `code` ← mã thứ `position`.
- **B4.** Nếu `code` có trong `first_seen`: trả `(first_seen[code], position)`, kết thúc.
- **B5.** `first_seen[code]` ← `position`; tăng `position` thêm 1; quay lại B2.

```mermaid
flowchart TD
    A([Bắt đầu: codes]) --> B["first_seen ← từ điển rỗng<br/>position ← 1"]
    B --> C{"position ≤ n?"}
    C -- Sai --> D[/"Trả None"/]
    C -- Đúng --> E["code ← mã thứ position"]
    E --> F{"code có trong first_seen?"}
    F -- Có --> G[/"Trả (first_seen[code], position)"/]
    F -- Chưa --> H["first_seen[code] ← position<br/>position ← position + 1"]
    H --> C
    D --> Z([Kết thúc])
    G --> Z
```

**Chạy tay với lô `201, 202, 203, 202, 201`:**

| Mã thứ | Mã | Đã gặp chưa? | Từ điển sau bước |
|---|---|---|---|
| 1 | 201 | Chưa | `{201: 1}` |
| 2 | 202 | Chưa | `{201: 1, 202: 2}` |
| 3 | 203 | Chưa | `{201: 1, 202: 2, 203: 3}` |
| 4 | 202 | Rồi, ở vị trí 2 | Không đổi, trả **(2, 4)** và dừng |
| 5 | 201 | Không xét tới | |

Hàm dừng ngay ở lần lặp gặp đầu tiên nên kết quả là mã thứ 4, không phải mã thứ 5. Phải **tra trước rồi mới ghi**: nếu ghi trước, mã thứ 1 sẽ bị coi là lặp với chính nó.

## 4. Ba cấu trúc dữ liệu song song

| Cấu trúc | Trả lời câu hỏi | Cập nhật khi nào |
|---|---|---|
| List `stock` | Hệ thống có những mã nào, theo thứ tự nhập? (chức năng 1, 5) | Thêm vào cuối mỗi khi có mã mới, trong `import_batch` |
| Tập `known` | Mã này đã có chưa? (chức năng 3) | Ngay sau khi thêm vào `stock`, trong `import_batch`, **trước khi xét mã tiếp theo** |
| Từ điển `positions` | Mã này ở vị trí thứ mấy? (chức năng 4) | Sau khi `import_batch` xong, trong `main.py`, ghi cho các mã vừa thêm |

- Chỉ có `stock` thì hỏi "có chưa", "ở đâu" đều phải duyệt list, O(m) mỗi lần.
- Chỉ có `known` thì mất thứ tự nhập và không biết vị trí.
- `known` phải cập nhật ngay trong vòng lặp. Nếu đợi hết lô, mã lặp trong chính lô sẽ được thêm hai lần (bẫy 3).
- `positions` không cần cập nhật giữa chừng vì trong lúc nhập lô không ai tra vị trí. Mã chỉ được thêm vào cuối nên vị trí các mã cũ không đổi, chỉ cần ghi các mã mới.

Ba cấu trúc phải luôn chứa cùng một tập mã. Riêng về thông tin, `positions` cũng trả lời được câu "có chưa", nhưng `known` giúp `import_batch` không phụ thuộc vào cách đánh số vị trí. Cái giá của tốc độ là bộ nhớ gấp vài lần, vẫn là O(m).

## 5. Số phép so và Big-O

**Bản cũ, lô n = 200.000 mã không lặp.** Mã thứ `j` so với `j - 1` mã đứng trước:

0 + 1 + 2 + … + (n - 1) = n(n - 1) / 2 = 200.000 × 199.999 / 2 = **19.999.900.000 phép so**

Bản mới chỉ cần 200.000 lần tra và 200.000 lần ghi từ điển.

**Big-O**, với `n` mã trong lô và `m` mã đã có trong hệ thống:

| Thao tác | Cách cũ | Cách mới |
|---|---|---|
| Kiểm tra lô | O(n²) | O(n) |
| Nhập lô | O(n · (m + n)), mỗi mã tra trong list | O(n) |
| Tra một mã | O(m) | O(1) |

Các số của cách mới là trung bình: tra bảng băm là O(1) trung bình, chỉ xấu đi khi rất nhiều mã cùng rơi vào một ô. Cách mới tốn thêm O(n) bộ nhớ cho `first_seen` và O(m + n) cho `known`, `positions`.
