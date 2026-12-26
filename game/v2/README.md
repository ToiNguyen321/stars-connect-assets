# Cấu hình Stars Connect

**Chỉ sửa [game/v2/app.json](app.json) của đúng nhánh.** [game/v1/app.json](../v1/app.json) do `scripts/sync_policy.py` sinh cho app cũ. Cả hai tệp cần đi trong cùng commit. GitHub không tự đồng bộ khi sửa một tệp bằng giao diện web. Không sửa trực tiếp v1. Không tăng số thư mục khi chỉ tăng phiên bản app.

| Nhánh | App đọc | Trạng thái trước khi ra mắt |
|---|---|---|
| main | Release | Tắt tải map. Không ép hoặc nhắc cập nhật trên mọi nền tảng |
| develop | Unity Editor và Android Test | Tải ba gói thử 61–100. Không nhắc cập nhật |

## Đổi cấu hình an toàn

1. Kiểm tra `git status -sb` và đồng bộ đúng nhánh. Thử trước trên develop. Đừng gộp cả nhánh develop vào main. Giữ riêng gói map, ngôn ngữ và liên kết tải của từng môi trường.
2. Mở tệp v2 hiện có bằng `features_tmp/version-config/index.html` trong repo Unity, hoặc sửa JSON trực tiếp. Nếu dùng giao diện, bấm **Mở app.json** trước khi chỉnh để giữ các trường đang dùng. Kiểm tra thay đổi rồi lưu tệp đã xuất đúng vào game/v2/app.json. **Về mặc định** xóa cả ngoại lệ và danh sách gói trong bản nháp.
3. Chạy các lệnh dưới ở gốc repo assets. Lệnh đầu ghi lại v1. Các lệnh sau kiểm tra dữ liệu. Nếu có lỗi, dừng và sửa trước khi đẩy.

```sh
python3 scripts/sync_policy.py
python3 -B scripts/test_policy.py
python3 scripts/check.py
python3 scripts/sync_maps.py --check
git diff --check
git diff -- game/v1/app.json game/v2/app.json
git status -sb
```

4. Xem lại riêng minimum và recommended từng nền tảng, bản đích, các màn vô hiệu hóa, tải map, gói có cờ required. Kiểm tra trên bản dưới mốc, bằng mốc và cao hơn. Kiểm tra cả chế độ máy bay. Commit cả v1 và v2. Sau push, đối chiếu lại cả hai tệp trên GitHub Raw của đúng nhánh. Cache có thể trả bản trước trong một thời gian.
5. Nếu cần quay lại, lấy tệp v2 từ commit đã kiểm tra bằng `git restore --source=<commit-tốt> -- game/v2/app.json` sau khi lưu các chỉnh sửa đang làm. Sinh lại v1, kiểm tra và tạo commit khôi phục. Khi chỉ cần gỡ ép cập nhật, bỏ cấu hình của nền tảng đó khỏi update. Đảm bảo không còn yêu cầu cập nhật map bắt buộc ngoài ý muốn.

## Mặc định và ví dụ

Tệp tối giản là `{"schemaVersion":2}`. Khi chưa có cấu hình hoặc không có mục phù hợp, game giữ 60 màn gốc, tiến độ, các gói hợp lệ đã cài, nền bình minh và lời chúc thành tích. Không tự tải map hay hiện lời nhắc. Các tính năng chưa được lập trình không thể bật qua tệp. Kích thước mỗi tệp tối đa 16 KiB UTF-8.

Ví dụ minh họa riêng cho Android dưới đây **không phải cấu hình phát hành**. Chỉ đặt phiên bản đích khi đã thử cài từ đúng địa chỉ đó.

```json
{
  "schemaVersion": 2,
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

| Bản đang dùng | V2 | V1 sau đồng bộ |
|---|---|---|
| Thấp hơn minimum | Bắt buộc khi nhận config mới hợp lệ | Bắt buộc |
| Từ minimum đến dưới recommended | Cho phép cập nhật hoặc để sau | Cho phép cập nhật hoặc để sau |
| Từ recommended đến dưới latest | Không nhắc | Không nhắc vì latest của v1 bằng recommended của v2 |
| Từ latest trở lên | Không nhắc | Không nhắc |

Giữ minimum ≤ recommended ≤ latest. Bỏ minimum nghĩa là 0.0.0. Bỏ recommended nghĩa là bằng minimum. Bỏ latest nghĩa là bằng recommended. Chỉ muốn đổi bản mới mà không nhắc thì đặt latest và url, bỏ hai mốc còn lại. Không có bản đích thì bỏ cả mục nền tảng. V1 nhận hai mốc 0.0.0 và URL trống khi không cần nhắc. Website có bản kê riêng trong manifests/version.json.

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
- V2 cần features.mapDownload.enabled bật và danh sách publicMaps hợp lệ. Dùng metadata của đúng gói đã ký. Đặt access bằng public. Với tệp có sẵn ở maps/61.map dùng direct bằng true. Với bản vá tại maps/v2/61.map dùng direct bằng false và version bằng 2. Mỗi first một mục. Đối chiếu packId, version, sizeBytes, sha256, languages và minimumAppVersion. Bản vá chữ dùng first bằng 1, packId bằng base-text, required bằng false. Không chép gói Dev sang main.
- V2 không tự đoán URL của gói bị thiếu. Khi tải tắt, vẫn đọc được các gói hợp lệ đã cài. Bật tải không tự cấp VIP. Không đưa nội dung riêng tư hay trả phí vào repo này, kể cả trên develop. Tệp công khai có thể được tải trực tiếp.
- V1 chỉ cho phép tải chuỗi công khai 61, 71, 86 nếu không có ràng buộc phiên bản, có đủ bản kê khớp index và minimumAppVersion của từng gói trực tiếp bằng 0.0.0. Nếu có ngoại lệ hoặc thêm gói khác, công cụ tắt tải v1. Không để nội dung mới cần giới hạn trong đường dẫn cũ vì máy cũ có thể giữ cache bật tải.
- V2 tải cấu hình lúc khởi động với thời hạn 4 giây. Mất mạng dùng giao diện đã lưu và dữ liệu đã cài, không dùng cache để ép cập nhật hoặc cho tải mới. Thiết bị không kết nối sẽ không biết thay đổi mới. V1 có thể vẫn thi hành chính sách đã lưu trong bản cũ.
