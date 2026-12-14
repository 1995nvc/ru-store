# ru. store

Plugin và module cho app nghe nhạc **ru.** trên iPhone. Trong app: Cài đặt → Nguồn nhạc → Plugin → Cửa hàng, bấm **Tải**.

| Tên | Loại | Để làm gì |
|---|---|---|
| Karaoke | Module | Tách giọng ca sĩ ngay trên iPhone |
| FlyOS | Plugin | Điều khiển máy phát nhạc FlyOS trong mạng Wi‑Fi |
| ru. server | Plugin | Nghe thư viện trên máy chủ ru. |

## Thêm hoặc cập nhật

1. Đặt plugin vào `plugins/<id>-<phiên bản>.ruplugin`, rồi sửa `items.json`.
2. Chạy `python3 update.py` để ghi lại `catalog.json` (địa chỉ, dung lượng, SHA-256).
3. Commit và push. App thấy bản mới sau vài phút.

Module lớn thì đặt vào `modules/` và đính kèm vào release ghi ở `"release"` trước khi push `catalog.json`.

Mô hình Karaoke: Spleeter 2stems của Deezer, giấy phép MIT, xem [KARAOKE-LICENSE.txt](KARAOKE-LICENSE.txt).
