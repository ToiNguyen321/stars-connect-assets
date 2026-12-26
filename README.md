# Stars Connect

## Quản lý cấu hình

[Hướng dẫn](game/v1/README.md) · [Cấu hình duy nhất](game/v1/app.json). Kiểm tra bằng `python3 scripts/check.py`.

## Tạm ngừng tải ứng dụng

Trang web chỉ cho chơi thử. Ba bản cài đã được rút khỏi đường dẫn hiện tại. Khi mở lại, hoàn tác riêng commit “Pause installer downloads” trên đúng nhánh để khôi phục liên kết, tệp và bản kê. Kiểm tra phiên bản trước khi đẩy. Việc này không bật cập nhật hoặc tải màn trong app.

## Tài liệu trước khi tạm ngừng tải

Trang tải đa ngôn ngữ và kho nội dung tĩnh cho game Unity Stars Connect. Mở `index.html` hoặc chạy `python3 -m http.server 8000 --bind 127.0.0.1` và truy cập http://127.0.0.1:8000.

| Đường dẫn | Nội dung |
| --- | --- |
| `game/v1/maps/` | Gói .map đã ký cho Unity, bắt đầu từ màn 61 |
| `game/v1/index.json` | Danh sách gói, dung lượng và SHA-256 để đối chiếu |
| `website/` | CSS, JavaScript, biểu tượng và danh sách ảnh màn chơi |
| `content/v1/` | Hình ảnh, dữ liệu màn, gói tranh và ảnh chụp. Mỗi nhóm có một ZIP |
| `downloads/` | Bản Android ARM64, Windows x64, macOS ARM64 và dự án iOS cục bộ |
| `manifests/` | [Danh sách tệp và SHA-256](docs/content-contract.md) |
| `scripts/` | Nhập bản xuất Unity và kiểm tra dữ liệu |

## Bản tải 0.1.1

[Trang tải](https://danikcn.github.io/stars-connect-assets/) chạy từ thư mục gốc trên main. [Bản kê](manifests/version.json) ghi kích thước và SHA-256 của APK Android ARM64 (versionCode 4), ZIP Windows x64 và ZIP macOS Apple Silicon. macOS dùng chữ ký ad hoc, chưa công chứng. Dự án Xcode iOS chỉ lưu cục bộ qua `sh scripts/ios.sh ../InfiniteSky`, chưa có IPA đã ký.

Bản release dùng en, zh-Hans, ja, es và pt-BR. Bản dev giữ thêm vi. Khi thay bản tải, cập nhật ba tệp trong downloads, manifests/version.json và các liên kết, dung lượng, tham số v trong index.html. Tránh chạy scripts/sync.py vì công cụ cũ ghi lại cả nội dung gốc và bản tải.

**Trước khi phát hành** · Tắt nhắc và ép cập nhật cho toàn bộ nền tảng. Tải map prod tắt. Ba bản tải hiện có là bản thử trước thay đổi cấu hình. Không sửa phiên bản trong game theo bản kê web.

## Map trong game

Game kèm 60 màn và hai bài tập. Bộ Release 61–100 đã thay gói demo Vườn sao trên main. [Bản kê](game/v1/index.json) liệt kê 61.map (61–70), 71.map (71–85) và 86.map (86–100). Tải map trong game vẫn tắt. Việc thay tệp trên máy chủ không thay gói demo đã cài trên thiết bị. Kiểm tra riêng máy có demo trước khi mở tải.

Chạy hai lệnh sau để kiểm tra ở thư mục gốc repo.

```sh
python3 scripts/check.py
python3 scripts/sync_maps.py --check
```

Sau khi duyệt, chỉ dùng `python3 scripts/sync_maps.py ../InfiniteSky/Builds/ReleaseMaps` để nối gói mới vào chuỗi tương thích. Kiểm tra lại và rà soát diff trước khi commit gói mới cùng game/v1/index.json. Giữ khóa trong UserSettings trên máy phát hành. Xem [quy ước nội dung](docs/content-contract.md) khi sửa gói cũ.
