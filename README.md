# ru. store

Plugin và module cho app nghe nhạc **ru.** trên iPhone. Trong app: Cài đặt → Cửa hàng, bấm **Tải** (từ bản sau 1.4.17).

| Tên | Loại | Để làm gì |
|---|---|---|
| Voc FT | Mô hình Karaoke | Tách giọng sạch nhất |
| Inst HQ 3 | Mô hình Karaoke | Huấn luyện riêng để lấy nhạc nền |
| Spleeter | Mô hình Karaoke | Nhẹ và nhanh nhất |
| FlyOS | Plugin | Điều khiển máy phát nhạc FlyOS trong mạng Wi‑Fi |
| ru. server | Plugin | Nghe thư viện trên máy chủ ru. |

## Thêm hoặc cập nhật

1. Đặt plugin vào `plugins/<id>-<phiên bản>.ruplugin`, rồi sửa `items.json`.
2. Chạy `python3 update.py` để ghi lại `catalog.json` (địa chỉ, dung lượng, SHA-256).
3. Commit và push. App thấy bản mới sau vài phút.

Module lớn thì đặt vào `modules/` và đính kèm vào release ghi ở `"release"` trước khi push `catalog.json`.

Voc FT và Inst HQ 3: Kimberley Jensen, dự án [Ultimate Vocal Remover](https://github.com/Anjok07/ultimatevocalremovergui), bản Core ML của [Gyoom](https://huggingface.co/gyoom/UVR-MDX-CoreML). Spleeter: Deezer. Đều theo giấy phép MIT, xem [KARAOKE-LICENSE.txt](KARAOKE-LICENSE.txt).
