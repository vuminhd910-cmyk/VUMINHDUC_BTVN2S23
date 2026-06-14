from datetime import datetime

def parse_and_inspect_date(date_str):
    """Kiểm tra tính hợp lệ của ngày tháng."""
    try:
        return datetime.strptime(date_str, "%Y-%m-%d")
    except ValueError:
        return None 