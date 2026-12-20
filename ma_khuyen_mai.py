"""Làm sạch danh sách mã khuyến mãi Xanh SM trước khi nạp lên hệ thống."""


def clean_codes(codes):
    # Chuẩn hóa, bỏ mã rỗng và loại trùng nhưng vẫn giữ thứ tự xuất hiện đầu tiên.
    seen = set()
    result = []

    for code in codes:
        code = code.strip().upper()
        if code and code not in seen:
            seen.add(code)
            result.append(code)

    return result


def new_codes(existing, incoming):
    # Chuyển mã cũ sang set một lần để tra cứu trung bình O(1).
    old = set(clean_codes(existing))
    result = []

    for code in clean_codes(incoming):
        if code not in old:
            result.append(code)

    return result


if __name__ == "__main__":
    batch = ["XANH50", " xanhtet ", "GIAM20", "", "XANH50", "Giam20 ", "SANBAY", "   "]
    print("Sau khi làm sạch:", clean_codes(batch))
    print("Mã mới:", new_codes(["GIAM20", "sanbay"], ["SANBAY", "DEMMUA", "giam20", "DEMMUA", "MUAXUAN"]))
    old = ["M%06d" % i for i in range(60000)]
    incoming = ["M%06d" % i for i in range(30000, 90000)]
    print("Đợt lớn:", len(new_codes(old, incoming)), "mã mới")
