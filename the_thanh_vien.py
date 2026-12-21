"""Thẻ thành viên WinMart: tra, đăng ký, tích điểm, đổi điểm, hủy thẻ theo số điện thoại."""


def normalize_phone(text):
    """Có sẵn. Bỏ khoảng trắng và dấu chấm trong số điện thoại."""
    return text.replace(" ", "").replace(".", "")


def make_members():
    """Có sẵn. Dữ liệu mẫu: số điện thoại -> điểm."""
    return {"0912345678": 120, "0987654321": 35, "0901112223": 0, "0933444555": 480}


def check_phone(phone):
    """Số đã chuẩn hóa: 10 chữ số, bắt đầu bằng 0; sai thì ValueError."""
    if len(phone) != 10 or not phone.startswith("0") or not phone.isdigit():
        raise ValueError("Số điện thoại phải gồm 10 chữ số, bắt đầu bằng 0")
    return phone


def _prepare_phone(text):
    """Chuẩn hóa khoảng trắng/dấu chấm/đầu-cuối và kiểm tra định dạng số điện thoại."""
    phone = normalize_phone(text.strip())
    return check_phone(phone)


def find_member(members, text):
    """Điểm của thành viên; không có thì ValueError("Không có thành viên <số>")."""
    phone = _prepare_phone(text)
    if phone not in members:
        raise ValueError(f"Không có thành viên {phone}")
    return members[phone]


def register(members, text):
    """Đăng ký thành viên mới với 0 điểm; trả số đã chuẩn hóa."""
    phone = _prepare_phone(text)
    if phone in members:
        raise ValueError("Số điện thoại đã là thành viên")
    members[phone] = 0
    return phone


def _parse_positive_int(raw_text, error_message):
    """Chuyển chuỗi sang số nguyên dương; sai thì ném ValueError."""
    cleaned = raw_text.strip()
    if not cleaned.isdigit():
        raise ValueError(error_message)
    value = int(cleaned)
    if value <= 0:
        raise ValueError(error_message)
    return value


def add_points(members, text, amount_text):
    """Tích điểm: mỗi 1.000 đồng hóa đơn được 1 điểm; trả (điểm cộng, tổng điểm)."""
    phone = _prepare_phone(text)
    if phone not in members:
        raise ValueError(f"Không có thành viên {phone}")

    cleaned_amount = amount_text.strip()
    if not cleaned_amount.isdigit():
        raise ValueError("Số tiền phải là số nguyên từ 1000 trở lên")
    amount = int(cleaned_amount)
    if amount < 1000:
        raise ValueError("Số tiền phải là số nguyên từ 1000 trở lên")

    earned = amount // 1000
    members[phone] += earned
    return earned, members[phone]


def redeem(members, text, points_text):
    """Đổi điểm; trả số điểm còn lại."""
    phone = _prepare_phone(text)
    if phone not in members:
        raise ValueError(f"Không có thành viên {phone}")

    points = _parse_positive_int(points_text, "Số điểm đổi phải là số nguyên dương")
    current_points = members[phone]
    if points > current_points:
        raise ValueError(f"Không đủ điểm (hiện có {current_points})")

    members[phone] = current_points - points
    return members[phone]


def cancel(members, text):
    """Hủy thẻ; trả số điểm bị hủy theo thẻ."""
    phone = _prepare_phone(text)
    if phone not in members:
        raise ValueError(f"Không có thành viên {phone}")
    return members.pop(phone)
