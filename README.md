# Stars Connect

Landing page tiếng Việt và kho nội dung tĩnh cho game Unity Stars Connect. Mở `index.html` hoặc chạy `python3 -m http.server 8000 --bind 127.0.0.1` và truy cập http://127.0.0.1:8000.

| Đường dẫn | Nội dung |
| --- | --- |
| `website/` | CSS, JavaScript, biểu tượng và chỉ mục dùng cả khi mở file trực tiếp |
| `content/v1/` | Hình ảnh, dữ liệu màn, gói tranh và ảnh chụp. Mỗi nhóm có một ZIP |
| `downloads/` | Bản Android ARM64, Windows x64, macOS ARM64 và dự án iOS cục bộ |
| `manifests/` | [Danh sách tệp và SHA-256](docs/content-contract.md) |
| `scripts/` | Nhập bản xuất Unity và kiểm tra dữ liệu |

## Cập nhật

Nguồn mặc định là repo stars-connect trong thư mục cùng cấp `../InfiniteSky`. Có thể truyền đường dẫn khác làm đối số đầu tiên. Dùng Python 3.9+ và tiện ích zip.

```sh
python3 scripts/sync.py ../InfiniteSky
sh scripts/ios.sh ../InfiniteSky
python3 scripts/check.py
```

Khi thay nội dung, tăng `revision` trong sync.py trước khi nhập để giữ nguyên các URL đã phát hành. Rà lại đường dẫn minh họa trong HTML và CSS, phiên bản game, số màn và kích thước bản tải khi đổi bản Unity. Ảnh chụp được tách từ hai báo cáo HTML trong Builds.

## Phát hành

GitHub Pages dùng nhánh main, thư mục gốc. Ba file Android, Windows và macOS nằm trực tiếp trong downloads. Dự án Xcode lớn nên được bỏ qua trong Git. Sau khi duyệt bản xuất để chia sẻ, đính kèm `Stars-Connect-iOS-Xcode.zip` vào GitHub Release mới nhất của repo này. Trang công khai tra cứu tên file đó qua GitHub API và dẫn tới danh sách Releases khi chưa có file hoặc API không khả dụng. Bản iOS cần Xcode và cấu hình ký trên máy người dùng.

Kho này phục vụ tệp tĩnh. Việc kích hoạt gói tải từ mạng trong Unity cần được triển khai riêng.
