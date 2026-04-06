# Ngày 1 — Bài Tập & Phản Ánh
## Nền Tảng LLM API | Phiếu Thực Hành

**Thời lượng:** 1:30 giờ  
**Cấu trúc:** Lập trình cốt lõi (60 phút) → Bài tập mở rộng (30 phút)

---

## Phần 1 — Lập Trình Cốt Lõi (0:00–1:00)

Chạy các ví dụ trong Google Colab tại: https://colab.research.google.com/drive/172zCiXpLr1FEXMRCAbmZoqTrKiSkUERm?usp=sharing

Triển khai tất cả TODO trong `template.py`. Chạy `pytest tests/` để kiểm tra tiến độ.

**Điểm kiểm tra:** Sau khi hoàn thành 4 nhiệm vụ, chạy:
```bash
python template.py
```
Bạn sẽ thấy output so sánh phản hồi của GPT-4o và GPT-4o-mini.

---

## Phần 2 — Bài Tập Mở Rộng (1:00–1:30)

### Bài tập 2.1 — Độ Nhạy Của Temperature
Gọi `call_openai` với các giá trị temperature 0.0, 0.5, 1.0 và 1.5 sử dụng prompt **"Hãy kể cho tôi một sự thật thú vị về Việt Nam."**

**Bạn nhận thấy quy luật gì qua bốn phản hồi?** (2–3 câu)
> *Câu trả lời của bạn*
Khi Temperature tăng dần từ 0.0 lên 1.5, câu trả lời thay đổi từ trạng thái gò bó, cứng nhắc (luôn đưa ra một kết quả duy nhất cho một thông tin thực tế) chuyển sang đa dạng, phong phú hơn. Tuy nhiên khi lên tới mức quá cao (1.5), mô hình bắt đầu bị "ảo giác" (hallucinate), dùng từ lủng củng và viết những sự thật sai lệch.

**Bạn sẽ đặt temperature bao nhiêu cho chatbot hỗ trợ khách hàng, và tại sao?**
> *Câu trả lời của bạn*
Nên đặt ở mức rất thấp (0.0 đến 0.2). Lý do là vì chatbot CSKH cần sự ổn định, chính xác, và bám sát chính sách của công ty thay vì "sáng tạo", tránh việc hôm nay nhân viên AI trả lời một kiểu, ngày mai lại sáng tác ra một chính sách đổi trả khác.
---

### Bài tập 2.2 — Đánh Đổi Chi Phí
Xem xét kịch bản: 10.000 người dùng hoạt động mỗi ngày, mỗi người thực hiện 3 lần gọi API, mỗi lần trung bình ~350 token.

**Ước tính xem GPT-4o đắt hơn GPT-4o-mini bao nhiêu lần cho workload này:**
> *Câu trả lời của bạn*
 Chỉ xét riêng bảng giá, 0.010 / 0.0006 = ~16.66. Vậy GPT-4o đắt hơn khoảng hơn 16 lần so với GPT-4o-mini. Cho workload kia, 10.5 triệu token một ngày sẽ tốn khoảng 105 USD (GPT-4o) so với chỉ vỏn vẹn ~6.3 USD (GPT-4o-mini).

**Mô tả một trường hợp mà chi phí cao hơn của GPT-4o là xứng đáng, và một trường hợp GPT-4o-mini là lựa chọn tốt hơn:**
> *Câu trả lời của bạn*
GPT-4o: Đáng tiền khi ứng dụng yêu cầu phân tích logic phức tạp, viết code, tư vấn pháp lý y tế, hoặc xử lý các bài toán suy luận đa bước.
GPT-4o-mini: Dùng cho khối lượng requests khổng lồ nhưng tác vụ lại đơn giản như: tóm tắt email, dịch thuật cơ bản, phân loại sắc thái bình luận (Tích cực/Tiêu cực), trích xuất thông tin form.
---

### Bài tập 2.3 — Trải Nghiệm Người Dùng với Streaming
**Streaming quan trọng nhất trong trường hợp nào, và khi nào thì non-streaming lại phù hợp hơn?** (1 đoạn văn)
> *Câu trả lời của bạn*
Streaming quan trọng nhất khi: Tạo ra giao diện chatbot cho người dùng cuối (như cách ChatGPT hoạt động). Nó tạo ra hiệu ứng gõ phím trực tiếp, giúp người dùng có cảm giác AI phản hồi ngay lập tức, tránh cảm giác phần mềm bị treo dù phản hồi thực tế có độ dài rất lớn.
Non-streaming (đợi xong mới trả ảnh) phù hợp khi: Dùng ở tầng Back-end ngầm để phân tích dữ liệu nguyên khối. Chẳng hạn như yêu cầu LLM trích xuất 1 đoạn text ra chuỗi chuẩn JSON. Hệ thống chỉ cần kết quả JSON toàn vẹn cuối cùng để đưa vào database chứ không cần từng đoạn chữ chạy.

## Danh Sách Kiểm Tra Nộp Bài
- [ ] Tất cả tests pass: `pytest tests/ -v`
- [ ] `call_openai` đã triển khai và kiểm thử
- [ ] `call_openai_mini` đã triển khai và kiểm thử
- [ ] `compare_models` đã triển khai và kiểm thử
- [ ] `streaming_chatbot` đã triển khai và kiểm thử
- [ ] `retry_with_backoff` đã triển khai và kiểm thử
- [ ] `batch_compare` đã triển khai và kiểm thử
- [ ] `format_comparison_table` đã triển khai và kiểm thử
- [ ] `exercises.md` đã điền đầy đủ
- [ ] Sao chép bài làm vào folder `solution` và đặt tên theo quy định 
