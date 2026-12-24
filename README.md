# Stars Connect

Landing page tiếng Việt và kho nội dung tĩnh cho game Unity Stars Connect. Mở `index.html` hoặc chạy `python3 -m http.server 8000 --bind 127.0.0.1` và truy cập http://127.0.0.1:8000.

| Đường dẫn | Nội dung |
| --- | --- |
| `game/v1/maps/` | Gói .map đã ký cho Unity, bắt đầu từ màn 61 |
| `game/v1/index.json` | Danh sách gói, dung lượng và SHA-256 để đối chiếu |
| `website/` | CSS, JavaScript, biểu tượng và danh sách ảnh màn chơi |
| `content/v1/` | Hình ảnh, dữ liệu màn, gói tranh và ảnh chụp. Mỗi nhóm có một ZIP |
| `downloads/` | Bản Android ARM64, Windows x64, macOS ARM64 và dự án iOS cục bộ |
| `manifests/` | [Danh sách tệp và SHA-256](docs/content-contract.md) |
| `scripts/` | Nhập bản xuất Unity và kiểm tra dữ liệu |

## Kho cập nhật trong game

Unity đọc trực tiếp `https://raw.githubusercontent.com/ToiNguyen321/stars-connect-assets/main/game/v1/maps/`. [61.map](game/v1/maps/61.map) chứa 10 màn thử Vườn sao 61–70. Khi đã cài đến màn 70, game yêu cầu `71.map`. Bản cũ vẫn có thể dùng nhánh map-demo-v1.

Xuất gói đã ký trong Unity vào Builds/Maps, sau đó chạy từ repo này.

```sh
python3 scripts/sync_maps.py ../InfiniteSky/Builds/Maps
python3 scripts/sync_maps.py --check
git diff --stat
git status --short game/v1
```

Chỉ commit các gói mới và index.json trong game/v1. Lệnh này giữ nguyên tệp đã phát hành và không cập nhật trang web. Giữ khóa trong UserSettings ở máy phát hành. Xem [quy ước nội dung](docs/content-contract.md).

## Landing page và bộ nội dung gốc

Nguồn mặc định là repo stars-connect trong thư mục cùng cấp `../InfiniteSky`. Có thể truyền đường dẫn khác làm đối số đầu tiên. Dùng Python 3.9+ và tiện ích zip.

```sh
python3 scripts/sync.py ../InfiniteSky
sh scripts/ios.sh ../InfiniteSky
python3 scripts/check.py
```

Khi thay nội dung, tăng `revision` trong sync.py trước khi nhập để giữ nguyên các URL đã phát hành. Rà lại đường dẫn minh họa trong HTML và CSS, phiên bản game, số màn và kích thước bản tải khi đổi bản Unity. Ảnh chụp được tách từ hai báo cáo HTML trong Builds.

## Phát hành

GitHub Pages dùng nhánh main, thư mục gốc. Ba file Android, Windows và macOS nằm trực tiếp trong downloads. Dự án Xcode chỉ dùng để phát triển cục bộ và được bỏ qua trong Git. Trang tải game chỉ hiển thị các bản dành cho người chơi.

Khi chỉ thêm màn chơi, dùng sync_maps.py. Script sync.py dành cho bản xuất trang web cũ và có thể ghi lại ảnh, bản kê cùng các bản tải.
