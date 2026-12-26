# Cấu hình Stars Connect

Chỉ sửa [game/v1/app.json](app.json). Nhánh main dùng cho Release, develop cho Editor và Android Test. Không cần thêm tệp khi tăng build hoặc phiên bản app.

Dùng `features_tmp/version-config/index.html` bên Unity hoặc sửa trực tiếp. Chạy `python3 scripts/check.py`, `python3 -B scripts/test_policy.py` và `python3 scripts/sync_maps.py --check`. Kiểm tra diff của đúng nhánh. Để khôi phục, lấy app.json từ commit đã kiểm tra của nhánh đó rồi chạy lại các bước trên.

## Trường trống từ Android 0.1.1 mã 10

Quy tắc sau áp dụng cho **trường chuỗi tùy chọn**. Bỏ trường, đặt `null`, `""` hoặc toàn khoảng trắng đều dùng giá trị mặc định. Khoảng trắng đầu và cuối bị loại bỏ. Chuỗi `"null"` là chữ, khác với giá trị JSON `null`.

| Trường | Khi để trống |
|---|---|
| `background`, `icon` | `dawn`, `default` |
| `minimum` | `0.0.0` |
| `recommended` | Lấy `minimum` đã xử lý |
| `latest` | Lấy `recommended` đã xử lý |
| `url` | Không hiện thông báo trên nền tảng đó. Các phần config hợp lệ khác vẫn áp dụng. Nếu có mốc lớn hơn 0.0.0, trang quản lý và công cụ kiểm tra sẽ cảnh báo |
| `prompt.repeat`, `prompt.style` | `always`, `standard` |
| `title`, `primary`, `secondary`, `retry` | Dùng câu trong app theo ngôn ngữ và chế độ hiện tại. Giữ nguyên các bản dịch khác |
| `message` | Ẩn dòng mô tả |
| `features.*.minVersion` | Không đặt mốc tối thiểu, vẫn xét cờ bật và ngoại lệ |
| Phần tử trống trong `excludeVersions` | Bỏ qua phần tử đó, giữ các phiên bản hợp lệ |

**Ví dụ**. Nếu minimum là 0.2.0, hai mốc còn lại trống và URL hợp lệ, các bản dưới 0.2.0 bị buộc cập nhật. Nếu chỉ có recommended là 0.2.0 và URL hợp lệ, các bản dưới 0.2.0 được nhắc tùy chọn. Để tắt hẳn, bỏ mục nền tảng hoặc đặt cả ba mốc về 0.0.0 và URL trống.

Giữ đúng kiểu cho `enabled` (true hoặc false), số trong `limits` (kể cả 0), `disabledLevels`, `excludeVersions` và `publicMaps` (mảng, rỗng dùng `[]`). Không đổi mốc sai định dạng, thứ tự sai hoặc URL ngoài danh sách cho phép thành mặc định. Những lỗi này vẫn có thể khiến app từ chối file mới. Không nới điều kiện cho dữ liệu bắt buộc của map như `minimumAppVersion`, `packId`, `access` và SHA-256. App không tự suy ra quyền tải từ giá trị trống.

Khi cần hỗ trợ bản thử mã 9 trở về trước, bỏ hẳn trường chuỗi không dùng thay vì nhập chuỗi rỗng ở mốc phiên bản. Trang quản lý loại bỏ trường chữ trống khi nhập và giữ URL trống nếu có. Trước khi đẩy, kiểm tra file xuất bằng `python3 scripts/check.py` trong repo assets.

## Nội dung thông báo từ Android 0.1.1 mã 9

Mỗi nền tảng có thể thêm `prompt` trong `update.android`, `update.ios`, `update.windows` hoặc `update.macos`. Ví dụ sau chỉ minh họa giá trị của `prompt`. Chính sách phiên bản và URL vẫn nằm bên cạnh trường này.

```json
{
  "repeat": "once",
  "style": "compact",
  "en": { "title": "A new sky awaits", "message": "Explore the latest stages.", "primary": "Update now", "secondary": "Later", "retry": "Check again" },
  "ja": { "message": "新しいステージをお楽しみください。" }
}
```

### Recommended và Force dùng chung mục nào?

Mỗi nền tảng có một mục `prompt` cho cả hai chế độ. Ví dụ `update.android.prompt.ja` là chữ tiếng Nhật của Android. Khi cùng lúc có cả hai mốc, chỉ hiện một hộp thoại. So sánh phiên bản cài với `minimum` trước, sau đó mới so với `recommended`.

| Trường | Recommended | Force |
|---|---|---|
| Điều kiện | minimum ≤ bản cài < recommended | Bản cài < minimum |
| title, message, style | Dùng chung | Dùng chung |
| primary | Mở url của nền tảng | Mở cùng url |
| secondary | Để sau, vào game | Không dùng |
| retry | Không dùng | Kiểm tra lại cấu hình |
| repeat | always, once hoặc daily | Bỏ qua, luôn hiện nếu đủ điều kiện và có cấu hình mới hợp lệ |

**Chưa có tiêu đề và mô tả riêng cho từng chế độ.** Nếu đặt chung, chọn câu phù hợp cho cả hai. Khi bỏ `title`, app tự chọn tiêu đề mặc định riêng cho khuyến nghị hoặc bắt buộc theo ngôn ngữ đang chơi. Nhãn nút chỉ thay đổi chữ, không thay đổi hành động. Giữ nhãn đúng chức năng.

**Mặc định trong app**. Không có `update` hoặc thiếu nền tảng thì không hiện thông báo. Bỏ cả `prompt` vẫn áp dụng mốc phiên bản, dùng kiểu tiêu chuẩn, nhắc mỗi lần mở game và dùng chữ tích hợp. Thiếu từng bản dịch thì chỉ trường đó quay về mặc định của ngôn ngữ đang chơi, thiếu `message` thì ẩn dòng mô tả. Prod có en, zh-Hans, ja, es, pt-BR. Dev có thêm vi. Không có dịch tự động.

**Tần suất tính từ lúc hộp thoại hiện**, không đợi nhấn Để sau. `always` là mỗi lần khởi động có cấu hình hợp lệ. `once` ghi nhớ đích gần nhất trên thiết bị. `daily` tính đủ 24 giờ theo đồng hồ thiết bị. Đổi `latest` từ 0.1.2 lên 0.1.3 hiện lại ngay lần mở có mạng tiếp theo nếu bản cài vẫn dưới `recommended`. Chỉ sửa chữ hoặc tăng versionCode không tạo đích mới. Muốn phát hành im lặng thì không nâng ngưỡng nhắc. Lúc offline không dùng cache để ép cập nhật. Không coi đây là kiểm tra quyền sở hữu nội dung.

- `title` tối đa 32, `message` 100, tên nút 22 đơn vị UTF-16. Không dùng thẻ định dạng hoặc xuống dòng. `primary` mở URL đã duyệt. `secondary` chỉ dành cho Để sau. `retry` chỉ dành cho Kiểm tra lại khi bắt buộc. Câu quá dài so với màn hình có thể trở về tiêu đề mặc định hoặc ẩn mô tả. Kiểm tra ảnh trước khi bật.
- App cũ chưa hỗ trợ `prompt` dùng giao diện tích hợp. Giữ file dưới 16 KiB. Chỉ cập nhật nội dung khi cần, tránh sao chép toàn bộ bản dịch mặc định.

## Mặc định và ví dụ

Tệp tối giản là `{"schemaVersion":1}`. Khi chưa có cấu hình hoặc không có mục phù hợp, game giữ 60 màn gốc, tiến độ, các gói hợp lệ đã cài, nền bình minh và lời chúc thành tích. Không tự tải map hay hiện lời nhắc. Các tính năng chưa được lập trình không thể bật qua tệp. Kích thước mỗi tệp tối đa 16 KiB UTF-8.

Ví dụ minh họa riêng cho Android dưới đây **không phải cấu hình phát hành**. Chỉ đặt phiên bản đích khi đã thử cài từ đúng địa chỉ đó.

```json
{
  "schemaVersion": 1,
  "update": {
    "android": {
      "minimum": "0.1.0",
      "recommended": "0.2.0",
      "latest": "0.3.0",
      "url": "https://danikcn.github.io/stars-connect-assets/downloads/Stars-Connect-Android.apk"
    }
  },
  "features": {
    "celebrations": { "minVersion": "0.2.0", "excludeVersions": ["0.2.5"] }
  },
  "limits": { "freeHint": { "default": 5, "0.2.0": 3, "1.0.0": 1 } }
}
```

### Cập nhật ứng dụng

Các khóa nền tảng là android, ios, windows và macos. So sánh từng phần số của Application.version, ví dụ 0.10.0 lớn hơn 0.9.0. Hai build có cùng Application.version cùng nhận một chính sách dù versionCode hoặc build iOS khác nhau.

| Bản đang dùng | Hành vi |
|---|---|
| Dưới minimum | Bắt buộc cập nhật khi lấy được cấu hình mới |
| Từ minimum đến dưới recommended | Có thể để sau |
| Từ recommended trở lên | Không nhắc, kể cả khi latest cao hơn |

Giữ minimum ≤ recommended ≤ latest. Bỏ minimum nghĩa là 0.0.0. Bỏ recommended nghĩa là bằng minimum. Bỏ latest nghĩa là bằng recommended. Chỉ muốn đổi bản mới mà không nhắc thì đặt latest và url, bỏ hai mốc còn lại. Không có bản đích thì bỏ cả mục nền tảng. Website có bản kê riêng trong manifests/version.json.

Không giả định client cũ hiểu trường mới. Bản đã đóng gói trước khi đổi tài khoản GitHub có thể trỏ tới URL cũ và từ chối tên miền tải mới. Không thể sửa danh sách tên miền đã nhúng bằng JSON. Cần cài binary tương thích trước khi dựa vào force update. Không ép khi bản đích chưa thực sự tải được.

### Tính năng

Mỗi ID chỉ có một dòng cấu hình. Bỏ enabled để dùng mặc định của ID. minVersion tính cả mốc. excludeVersions chỉ tắt đúng các bản trong danh sách. Không có mục tương ứng thì không cần tạo ngoại lệ cho bản mới.

| ID | Mặc định | Phạm vi |
|---|---|---|
| mapDownload | Tắt | Công tắc chung cho tải mới và sửa dữ liệu |
| mapUpdates | Bật | Cho phép gói theo đường dẫn phiên bản khi công tắc chung bật |
| baseText | Bật | Cho phép bản vá chữ 1–60 khi công tắc chung bật |
| background | Bật | Cho phép chọn nền có sẵn qua trường background |
| celebrations | Bật | Hiện thông báo thành tích, không xóa thành tích đã đạt |

limits chọn mốc cao nhất không vượt phiên bản hiện tại, rồi dùng default hoặc giá trị trong app nếu không có mốc. freeHint chỉ là ví dụ cho bộ đọc, chưa thay đổi luật gợi ý. VIP, quảng cáo, shop và sự kiện chưa được triển khai. Remote không cấp quyền sở hữu hoặc thay đổi logic đã đóng gói.

### Map và ngoại tuyến

- Dữ liệu vẫn ở [game/v1/maps](../v1/maps/) và [index.json](../v1/index.json). Phiên bản cấu hình và phiên bản gói độc lập.
- App cần features.mapDownload.enabled bật và danh sách publicMaps hợp lệ. Dùng metadata của đúng gói đã ký. Đặt access bằng public. Với tệp có sẵn ở maps/61.map dùng direct bằng true. Với bản vá tại maps/v2/61.map dùng direct bằng false và version bằng 2. Mỗi first một mục. Đối chiếu packId, version, sizeBytes, sha256, languages và minimumAppVersion. Bản vá chữ dùng first bằng 1, packId bằng base-text, required bằng false. Không chép gói Dev sang main.
- App không tự đoán URL của gói bị thiếu. Khi tải tắt, vẫn đọc được các gói hợp lệ đã cài. Bật tải không tự cấp VIP. Không đưa nội dung riêng tư hay trả phí vào repo này, kể cả trên develop. Tệp công khai có thể được tải trực tiếp.
- App tải cấu hình lúc khởi động với thời hạn 4 giây. Mất mạng dùng giao diện đã lưu và dữ liệu đã cài, không dùng cache để ép cập nhật hoặc cho tải mới. Thiết bị không kết nối sẽ không biết thay đổi mới.
