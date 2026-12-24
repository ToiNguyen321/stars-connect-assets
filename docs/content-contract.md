# Kho nội dung Stars Connect

Đọc các bản kê JSON trong `manifests/` với `schemaVersion = 1`. Mọi `path` tính từ thư mục chứa index.html, bao gồm tiền tố repo khi dùng GitHub Pages.

| Bản kê | Dữ liệu |
| --- | --- |
| assets.json | Nền trời, ảnh bộ sưu tập và minh họa |
| maps.json | catalog.json, bốn gói hành trình và hai bài tập |
| artworks.json | Tệp .skypack cho Unity Editor và các ảnh nguồn. Giải nén cùng cây thư mục để giữ đường dẫn source |
| gallery.json | 60 ảnh màn chơi và 10 ảnh giao diện JPEG kèm alt |
| version.json | Phiên bản game và đường dẫn bản tải trong Git. downloads.ios để null vì dự án Xcode phát hành riêng |

Mỗi nhóm có `revision`, `bundle` và `items`. Cả ZIP và từng tệp có `path`, `bytes`, `sha256` dạng hex. Mỗi item còn có `id`, `version` và `dependencies` là danh sách ID cần tải cùng. ID bao gồm tên nhóm và đường dẫn tương đối trong ZIP.

Ví dụ lấy `manifests/maps.json`, tìm ID `maps/catalog.json`, tải tệp và các dependencies hoặc lấy toàn bộ từ `bundle.path`. Kiểm tra kích thước và SHA-256 trước khi sử dụng. Giữ phiên bản hợp lệ gần nhất nếu mạng lỗi. SHA-256 giúp phát hiện sai lệch tệp, việc xác thực nguồn phát hành cần cơ chế chữ ký riêng.

Đây là dữ liệu gốc của 60 màn đi kèm game. Chưa có gói mở rộng hoặc Unity AssetBundle để cài trực tiếp trong game.
