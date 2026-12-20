1. Chạy tay kịch bản (mã hiện tại)
Mã hiện tại chỉ gọi strip(), chưa gọi upper(). Vì vậy, các chuỗi khác kiểu chữ vẫn là các phần tử khác nhau. set loại trùng theo giá trị chuỗi sau strip() nhưng không bảo toàn thứ tự.
Mã đầu vào	Sau chuẩn hóa bằng mã hiện tại (strip)	Kết quả mã hiện tại
"""XANH50"""	"""XANH50"""	Được giữ
""" xanhtet """	"""xanhtet"""	Được giữ
"""GIAM20"""	"""GIAM20"""	Được giữ
""""""	""""""	Sai: mã rỗng vẫn được giữ
"""XANH50"""	"""XANH50"""	Bị set loại do trùng chính xác
"""Giam20 """	"""Giam20"""	"Sai: khác ""GIAM20"" vì chưa đổi chữ hoa"
"""SANBAY"""	"""SANBAY"""	Được giữ
"""   """	""""""	Trùng với chuỗi rỗng đã có
Tập giá trị cuối cùng của mã hiện tại là:
{"XANH50", "xanhtet", "GIAM20", "", "Giam20", "SANBAY"}.

Do dùng list(set(...)), thứ tự của danh sách kết quả không được đảm bảo. Kết quả đúng phải là:
['XANH50', 'XANHTET', 'GIAM20', 'SANBAY'].
2. Thứ tự của set giữa các lần chạy
Không thể kết luận thứ tự của list(set(...)) sẽ giống nhau giữa ba lần chạy. Python dùng hash() để xác định vị trí lưu trữ/tra cứu khóa trong set. Hash của chuỗi (str) được ngẫu nhiên hóa theo từng tiến trình Python (hash randomization), nên khi chạy chương trình ở các tiến trình khác nhau, thứ tự duyệt set có thể thay đổi.

Ngay cả khi một số lần chạy tình cờ in ra cùng thứ tự, đó vẫn không phải cam kết của set. Không được dựa vào thứ tự này để quyết định thứ tự hiển thị mã khuyến mãi.
3. Thiết kế set đã gặp + list kết quả (chạy tay)
Cách sửa: chuẩn hóa từng mã bằng strip().upper(), bỏ mã rỗng; dùng seen để kiểm tra nhanh mã đã gặp và result để lưu theo thứ tự đầu tiên.
Mã đầu vào	Sau strip().upper()	seen sau khi xử lý	result sau khi xử lý
"""XANH50"""	"""XANH50"""	"{""XANH50""}"	"[""XANH50""]"
""" xanhtet """	"""XANHTET"""	"{""XANH50"", ""XANHTET""}"	"[""XANH50"", ""XANHTET""]"
"""GIAM20"""	"""GIAM20"""	"{""XANH50"", ""XANHTET"", ""GIAM20""}"	"[""XANH50"", ""XANHTET"", ""GIAM20""]"
""""""	""""""	Không đổi; bỏ qua mã rỗng	Không đổi
"""XANH50"""	"""XANH50"""	Không đổi; mã đã gặp	Không đổi
"""Giam20 """	"""GIAM20"""	Không đổi; mã đã gặp	Không đổi
"""SANBAY"""	"""SANBAY"""	"{""XANH50"", ""XANHTET"", ""GIAM20"", ""SANBAY""}"	"[""XANH50"", ""XANHTET"", ""GIAM20"", ""SANBAY""]"
"""   """	""""""	Không đổi; bỏ qua mã rỗng	Không đổi
Lưu ý: thứ tự hiển thị các phần tử bên trong seen không có ý nghĩa và không được sử dụng làm kết quả. result mới là danh sách bảo toàn thứ tự.
4. Chi phí của new_codes
Ở mã cũ, old là list có m mã. Phép code not in old phải lần lượt so sánh tối đa m phần tử, nên tốn O(m) cho một lần kiểm tra. Với n mã mới, vòng lặp kiểm tra tốn O(n × m). Cộng chi phí làm sạch hai danh sách, độ phức tạp tổng thể là O(nm + n + m), thường viết gọn là O(nm) khi n, m đều lớn.

Cách sửa:
- Làm sạch existing, sau đó chuyển sang set đúng một lần: O(m) trung bình.
- Làm sạch incoming: O(n) trung bình.
- Mỗi phép code in old trên set có chi phí O(1) trung bình; thực hiện n lần: O(n) trung bình.
Vì vậy, new_codes sau sửa có độ phức tạp thời gian trung bình O(n + m). Trường hợp xấu do va chạm hash có thể cao hơn, nhưng với set của Python, tra cứu trung bình là O(1).
5. Số đo khi kích thước gấp đôi
Đo bằng time.perf_counter() trên cùng môi trường Python, lấy trung vị của 3 lần chạy cho mỗi kích thước. Dữ liệu: existing có n mã; incoming có n mã, trong đó một nửa trùng với mã cũ và một nửa là mã mới. Số đo thực tế có thể khác theo máy và tải hệ thống.
Số mã mỗi bên	Mã cũ (giây)	Sau sửa (giây)
5.000	0,1892	0,00175
10.000	0,8142	0,00407
20.000	3,6669	0,01085
Khi tăng gấp đôi từ 5.000 lên 10.000:
- Mã cũ tăng khoảng 4,3 lần.
- Mã mới tăng khoảng 2,3 lần.
Khi tăng gấp đôi từ 10.000 lên 20.000:
- Mã cũ tăng khoảng 4,5 lần.
- Mã mới tăng khoảng 2,7 lần.
Mã cũ tăng gần theo bình phương vì có vòng lặp lồng với phép tìm kiếm trong list. Mã mới tăng gần tuyến tính; số đo thực tế có dao động do chi phí khởi tạo, cấp phát bộ nhớ và tải máy.
6. Vì sao không sắp xếp
Sắp xếp set theo bảng chữ cái chỉ tạo thứ tự từ điển, không khôi phục thứ tự xuất hiện ban đầu trong bảng tính. Ví dụ, nếu người gửi nhập ["XANH50", "DEMMUA"], sắp xếp sẽ đưa "DEMMUA" lên trước "XANH50", trái với yêu cầu giữ thứ tự hiển thị theo lần xuất hiện đầu tiên. Vì vậy phải duyệt dữ liệu gốc, dùng set để kiểm tra trùng và list để lưu thứ tự.
7. Bộ nhớ phụ
Gọi k là số mã phân biệt sau chuẩn hóa:
- clean_codes: seen lưu tối đa k mã và result lưu k mã, nên bộ nhớ phụ là O(k).
- new_codes: set old lưu tối đa m mã; danh sách mã incoming đã làm sạch và danh sách kết quả có tối đa n mã. Tổng bộ nhớ phụ là O(m + n).
Các cấu trúc set/list đều tăng theo số lượng mã đầu vào, không tạo ma trận hay cấu trúc có độ lớn O(nm).
8. Bộ dữ liệu thử
Dữ liệu	Kết quả mong đợi	Sau khi sửa
Đợt rỗng: []	[]	[]
"Chỉ có mã rỗng/khoảng trắng: ["""", ""   "", ""  ""]"	[]	[]
"Cùng một mã viết ba kiểu: [""giam20"", "" GIAM20 "", ""Giam20""]"	"[""GIAM20""]"	"[""GIAM20""]"
"Mã mới trùng mã cũ khác hoa thường: existing=[""giam20""], incoming=[""GIAM20"", ""DEMMUA""]"	"[""DEMMUA""]"	"[""DEMMUA""]"
"Đợt không có mã mới: existing=[""XANH50"", ""GIAM20""], incoming=["" xanh50 "", ""giam20""]"	[]	[]