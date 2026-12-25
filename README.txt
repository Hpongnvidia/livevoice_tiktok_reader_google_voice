LIVEVOICE — ĐỌC BÌNH LUẬN TIKTOK LIVE

Yêu cầu: Python 3.10 trở lên.

1. Giải nén thư mục.
2. Mở Terminal/CMD tại thư mục này.
3. Cài thư viện:
   pip install -r requirements.txt
4. Chạy máy chủ:
   uvicorn main:app --host 127.0.0.1 --port 8000
5. Mở trình duyệt:
   http://127.0.0.1:8000
6. Nhập username TikTok (không cần @) của tài khoản đang LIVE rồi bấm Kết nối LIVE.
7. Cho phép âm thanh/giọng đọc trong trình duyệt nếu được hỏi.

LƯU Ý
- Đây là bản mẫu chạy trên máy tính của bạn; muốn đưa lên Internet cần deploy backend Python lên máy chủ có hỗ trợ kết nối WebSocket ra ngoài.
- TikTokLive là thư viện bên thứ ba không chính thức, không được TikTok bảo trợ. Giao thức có thể thay đổi; không đảm bảo hoạt động với mọi phòng LIVE.
- Trình duyệt cần có giọng đọc tiếng Việt (Web Speech API). Giọng có sẵn tùy hệ điều hành/trình duyệt.

GIỌNG ĐỌC GOOGLE
- Website sẽ tự ưu tiên giọng tiếng Việt có tên Google nếu trình duyệt/máy tính cung cấp.
- Bạn có thể chọn giọng có biểu tượng ⭐ Google trong danh sách giọng đọc.
- Nếu không thấy giọng Google Tiếng Việt, Chrome hoặc hệ điều hành hiện tại chưa cung cấp giọng đó. Website sẽ dùng giọng tiếng Việt mặc định có sẵn.
- Muốn có giọng Google ổn định trên mọi thiết bị cần tích hợp dịch vụ Google Cloud Text-to-Speech và API key riêng.

ƯU TIÊN CHỊ GOOGLE
- Phiên bản này ưu tiên giọng tiếng Việt Google trong danh sách giọng đọc.
- Nếu trình duyệt có tên giọng thể hiện rõ nữ/female, website sẽ ưu tiên giọng đó trước.
- Nhiều trình duyệt chỉ hiện tên "Google Tiếng Việt" và không công khai giới tính; khi đó không thể xác minh chắc chắn giới tính chỉ bằng Web Speech API.
- Để chọn đúng giọng nữ Google Cloud cố định (ví dụ một voice nữ vi-VN được Google Cloud hỗ trợ), cần tích hợp Google Cloud Text-to-Speech và API key/billing của tài khoản Google Cloud.

GIỌNG MẪU NGƯỜI DÙNG GỬI
- Đã thêm file voice_sample.mp3 và nút "Nghe giọng mẫu bạn gửi" để phát lại đúng đoạn âm thanh bạn tải lên.
- Lưu ý quan trọng: đây là một đoạn ghi âm cố định dài khoảng 2,16 giây, không phải bộ máy tổng hợp giọng nói. Nó không thể tự đọc nội dung bình luận mới.
- Phần đọc bình luận trực tiếp vẫn dùng giọng TTS tiếng Việt mà trình duyệt cung cấp. Muốn mọi bình luận được đọc bằng đúng chất giọng trong mẫu cần dịch vụ TTS/voice-cloning hỗ trợ tạo giọng từ mẫu và có quyền sử dụng giọng đó; đoạn mẫu ngắn này chưa đủ để đảm bảo tạo bản sao giọng chính xác.
