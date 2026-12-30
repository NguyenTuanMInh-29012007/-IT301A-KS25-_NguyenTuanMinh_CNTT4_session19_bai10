"""Bảng thi đua tài xế FUTA: xếp nhiều tiêu chí bằng sorted, key và tính ổn định."""

RULES = ("thi đua", "danh bạ")


def normalize(text):
    """Có sẵn. Bỏ khoảng trắng hai đầu, đổi sang chữ thường."""
    return text.strip().lower()


def valid_drivers(drivers):
    """Trả (list tài xế hợp lệ, list thông báo bỏ qua); điểm phải từ 0 đến 5, số chuyến không âm."""
    val_drives = []
    skipped = []

    for driver in drivers:
        if not (0 <= driver[3] <= 5):
            skipped.append(f"Bỏ qua {driver[0]}: điểm {driver[3]}")
        elif driver[2] < 0:
            skipped.append(f"Bỏ qua {driver[0]}: số chuyến {driver[2]}")
        else:
            val_drives.append(driver)

    return val_drives, skipped



def rank_drivers(drivers, rule):
    """List mã tài xế theo quy tắc; quy tắc sai trả thông báo "Quy tắc không hợp lệ: ..."."""
    rule = normalize(rule)

    if rule not in RULES:
        return f"Quy tắc không hợp lệ: {rule}"

    if rule == "thi đua":
        sort = sorted(drivers, key=lambda d: (-d[3], -d[2], d[0]))
    else:
        by_code = sorted(drivers, key=lambda d: d[0])
        sort = sorted(by_code, key=lambda d: normalize(d[1]), reverse=True)

    result = []

    for d in sort:
        result.append(d[0])

    return result


def board(drivers, rule, k):
    """Bảng k dòng "1. TX098 Hưng 4.9 điểm, 61 chuyến" sau khi bỏ bản ghi lỗi, rồi các dòng "Bỏ qua ..."."""
    rule_clean = normalize(rule)
    if rule_clean not in RULES:
        return [f"Quy tắc không hợp lệ: {rule}"]

    valid, skipped = valid_drivers(drivers)
    ranked_codes = rank_drivers(valid, rule_clean)

    driver_map = {}
    for d in valid:
        driver_map[d[0]] = d

    limit = max(0, k)
    lines = []
    rank = 1
    for code in ranked_codes:
        if rank > limit:
            break
        d = driver_map[code]
        lines.append(f"{rank}. {d[0]} {d[1]} {d[3]} điểm, {d[2]} chuyến")
        rank += 1

    for msg in skipped:
        lines.append(msg)

    return lines


if __name__ == "__main__":
    drivers = [
        ("TX204", "Minh", 52, 4.8),
        ("TX117", "Khang", 61, 4.9),
        ("TX309", "Long", 48, 4.8),
        ("TX150", "Minh", 52, 4.8),
        ("TX221", "Tâm", 40, 4.6),
        ("TX098", "Hưng", 61, 4.9),
        ("TX999", "Phúc", 30, 5.5),
    ]
    print("\n".join(board(drivers, "Thi đua", 4)))
    print("Danh bạ:", rank_drivers(valid_drivers(drivers)[0], " danh bạ "))
    print(board(drivers, "doanh thu", 3))
    print(len(board(drivers, "thi đua", 0)), len(board(drivers, "thi đua", 99)))
