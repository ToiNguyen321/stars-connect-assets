# Stars Connect

## Quản lý cấu hình

[Hướng dẫn](game/v1/README.md) · [Cấu hình duy nhất](game/v1/app.json). Kiểm tra bằng `python3 scripts/check.py`.

## Tạm ngừng tải ứng dụng

Trang web chỉ cho chơi thử. Ba bản cài đã được rút khỏi đường dẫn hiện tại. Khi mở lại, hoàn tác riêng commit “Pause installer downloads” trên đúng nhánh để khôi phục liên kết, tệp và bản kê. Kiểm tra phiên bản trước khi đẩy. Việc này không bật cập nhật hoặc tải màn trong app.

## Tài liệu trước khi tạm ngừng tải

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

Ứng dụng test và Unity Editor dùng nhánh `develop`. Bản Android release dùng `main`. Mỗi nhánh có `game/v2/app.json`, `game/v1/app.json`, `game/v1/maps/` và `game/v1/index.json` riêng. Bộ thử 61–100 có ba gói bắt đầu từ màn 61, 71 và 86. Trên develop, tắt liên kết cập nhật bản thật và dùng Firebase test để thử thông báo.

## Kiểm duyệt trước khi đẩy

1. Kiểm tra nhánh bằng `git status -sb`. Làm và thử trên develop. Chỉ chuyển từng tệp đã duyệt sang main khi có lệnh phát hành. Giữ nguyên chính sách cập nhật, cờ tải map và gói đã phát hành trên main. Không gộp cả nhánh develop.
2. Duyệt tranh, nét, sao, khớp nối, độ khó và cách giải theo `../InfiniteSky/Docs/MAP_CREATION_RULES.md`. Dùng Unity kiểm tra chữ ký và cài thử đúng thứ tự. Đối chiếu danh mục, ID và tiến độ cũ. Chạy script xử lý ảnh ở repo Unity trước khi tạo gói. Xem lại ảnh và bản xem trước, kể cả dấu nhìn thấy.
3. Đưa ảnh thay đổi vào revision mới, tạo lại ZIP cùng bản kê. Giữ đường dẫn đã phát hành. Hai nhóm assets và artworks đang dùng ZIP v2. Các tệp giữ nguyên có thể tiếp tục dùng URL v1.
4. Chạy `python3 scripts/review_release.py develop` từ repo này. Dùng `--unity đường_dẫn_repo_Unity` nếu hai repo không cùng thư mục cha. Cần Python 3.9+, Bash và ExifTool. Script so nhánh, cấu hình cập nhật, map, bản kê, ZIP và quét metadata trên bản sao ảnh đang dùng. Lỗi hoặc ảnh cần xử lý sẽ chặn kiểm duyệt. Script không phát hiện watermark ẩn trong pixel.
5. Trước khi phát hành, chạy lại với đối số `main` trên nhánh main đã có bộ kiểm tra. Sau khi đẩy, đối chiếu SHA-256 từ GitHub Raw. Thử cài trên máy riêng và kiểm tra khi mất mạng.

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
