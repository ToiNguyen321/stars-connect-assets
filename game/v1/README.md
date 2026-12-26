# Điều khiển bản phát hành Stars Connect

Game đọc [app.json](app.json) qua HTTPS khi mở màn Boot. Thử thay đổi ở nhánh `develop` cho Android Test và Editor. Nhánh `main` phục vụ người chơi. Chỉ cập nhật main sau khi duyệt phát hành. Không cần thay đổi website.

| Trường | Giá trị |
| --- | --- |
| schemaVersion | Giữ số 1 |
| mapDownloadsEnabled | Boolean. Chỉ true mới cho phép tải thêm. False vẫn giữ gói đã cài. |
| disabledLevels | Danh sách số màn tạm khóa. Ví dụ `[63, 67]` giữ nguyên số màn với dấu chấm than, bỏ qua khi chơi và ẩn ảnh trong Sưu tập. Đặt `[]` để mở lại. Không thay đổi gói map hoặc xóa ảnh trên máy. |
| background | dawn hoặc sky0, sky1, sky2, sky3. Các ảnh đã nằm trong app |
| icon | default hoặc orbit. Chọn biểu tượng đề xuất trong Cài đặt trên iOS và Android. Người chơi xác nhận đổi |
| android, ios, windows, macos | Chính sách riêng cho từng nền tảng |
| latest | Phiên bản mới nhất đang tải được, gồm ba số như 0.2.0 |
| minimum | Phiên bản thấp nhất được chơi, nhỏ hơn hoặc bằng latest |
| url | Liên kết HTTPS đến đúng bản phát hành |

Ví dụ khi phát hành 0.2.0, giữ minimum ở 0.1.0 để người dùng 0.1.0 có thể chọn cập nhật sau. Khi bắt buộc chuyển sang 0.2.0, đặt minimum bằng 0.2.0. Bản đúng minimum vẫn chơi được. Không nâng minimum trước khi thử cài bản mới từ đúng URL trên từng hệ điều hành.

Đặt cả hai phiên bản về 0.0.0 và url rỗng để tắt kiểm tra cho một nền tảng, như iOS hiện tại. iOS dùng liên kết apps.apple.com có ID ứng dụng. Android có thể dùng Google Play đúng mã ứng dụng. Các bản tải trực tiếp dùng https://toinguyen321.github.io/stars-connect-assets/downloads/ và giữ nguyên tên bản tải thích hợp.

Khi lỗi mạng, game dùng cấu hình hợp lệ đã lưu. Máy chưa có cấu hình vẫn được chơi ngoại tuyến. Để gỡ yêu cầu cập nhật, hạ minimum rồi chọn Kiểm tra lại khi có mạng. GitHub Raw có thể giữ bản cũ trong bộ nhớ đệm một thời gian.
