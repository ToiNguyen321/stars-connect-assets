# Cấu hình tương thích bản cũ

**Không sửa trực tiếp app.json ở đây.** Chỉnh [v2](../v2/app.json), chạy `python3 scripts/sync_policy.py` ở gốc repo rồi kiểm tra cả hai tệp. Xem [hướng dẫn vận hành và khôi phục](../v2/README.md).

V1 chỉ hiểu minimum và latest. Công cụ lấy recommended của v2 làm latest của v1 để một bản cập nhật im lặng không biến thành lời nhắc. Các tệp [map](maps/) và [bản kê](index.json) vẫn dùng đường dẫn hiện tại.
