from storage.disk_manager import calculate_disk_blocks
from storage.io_helper import safe_create_dir
from analytics.time_validator import parse_and_inspect_date

raw_files = [
    {"filename": "pod_ep1.mp3", "size_bytes": 4500, "duration_sec": 180, "upload_at": "2026-06-10"},
    {"filename": "movie_trailer.mp4", "size_bytes": 105000, "duration_sec": 145, "upload_at": "2026-06-31"},
    {"filename": "clip_short.mp4", "size_bytes": 8200, "duration_sec": 15, "upload_at": "2026-05-15"}
]

def run_processor():
    print("======== HỆ THỐNG QUẢN LÝ LƯU TRỮ RIKKEI MEDIA =======")
    print("[SYSTEM] Kiểm tra hạ tầng lưu trữ... Hoàn tất.")
    print("-" * 75)
    
    success_count = 0
    for file_info in raw_files:
        name = file_info["filename"]
        date_obj = parse_and_inspect_date(file_info["upload_at"])
        
        if not date_obj:
            print(f"[TỆP TIN: {name}]\n + Trạng thái phân loại: 🔴 THẤT BẠI (Lỗi: Định dạng ngày upload '{file_info['upload_at']}' không tồn tại)\n")
            continue
            
        blocks = calculate_disk_blocks(file_info["size_bytes"])
        file_type = "audio" if name.endswith(".mp3") else "video"
        safe_create_dir(f"media_vault/{file_type}")
        
        success_count += 1
        print(f"[TỆP TIN: {name}]")
        print(f" + Dung lượng thực tế: {file_info['size_bytes']:,} Bytes")
        print(f" + Số khối phân vùng (4KB Block): {blocks} Blocks")
        print(f" + Trạng thái phân loại: 🟢 HỢP LỆ (Lưu trữ vào thư mục '{file_type}')\n")

    print("========================================================")
    print(f"TIẾN ĐỘ QUÉT: Hoàn thành xử lý {success_count}/{len(raw_files)} tệp tin thành công. Hệ thống ổn định.")

if __name__ == "__main__":
    run_processor() 