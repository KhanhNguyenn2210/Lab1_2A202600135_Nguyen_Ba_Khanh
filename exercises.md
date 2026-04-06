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
> Khi temperature = 0, câu trả lời rất ổn định, gần như giống nhau giữa các lần chạy và mang tính chính xác, ít sáng tạo. Khi tăng lên 0.5–1.0, nội dung bắt đầu đa dạng hơn, có thêm yếu tố thú vị và sáng tạo. Ở mức 1.5, câu trả lời trở nên rất ngẫu nhiên, đôi khi kém sự   nhất quán hoặc ít liên quan hơn đến câu hỏi, khiến câu trả lời bị rối sai chủ đề mà mình hỏi.  

**Bạn sẽ đặt temperature bao nhiêu cho chatbot hỗ trợ khách hàng, và tại sao?**
> Khi hỗ trợ khách hàng thì temperature nên bé hơn 1.0 tại lúc đó khách hàng cần câu trả lời chính xác nhất không bị lan man sang những thứ khác.

---

### Bài tập 2.2 — Đánh Đổi Chi Phí
Xem xét kịch bản: 10.000 người dùng hoạt động mỗi ngày, mỗi người thực hiện 3 lần gọi API, mỗi lần trung bình ~350 token.

**Ước tính xem GPT-4o đắt hơn GPT-4o-mini bao nhiêu lần cho workload này:**
> 10.000 × 3 × 350 = 10.5 triệu token/ngày  
chi phí 
GPT-4o: 5 đô / 1M token
GPT-4o-mini: 0.15 đô  / 1M token
với 10.5 triệu token thì GPT-4o đắt hơn 30 đến 35 lần trong trường hợp này

**Mô tả một trường hợp mà chi phí cao hơn của GPT-4o là xứng đáng, và một trường hợp GPT-4o-mini là lựa chọn tốt hơn:**
> khi cần câu trả lời cần tính suy luận cao: như tư vấn về thuốc thang khi gặp bệnh , xử lý yêu cầu phức tạp như coding  thì ta cần GPT_4o, trường hợp cần tóm tắt văn bản hay những câu hỏi trả lời dựa trên file word upload vào thì ta chỉ cần GPT-4o-mini.


---

### Bài tập 2.3 — Trải Nghiệm Người Dùng với Streaming
**Streaming quan trọng nhất trong trường hợp nào, và khi nào thì non-streaming lại phù hợp hơn?** (1 đoạn văn)
> Streaming quan trọng nhất khi cần phản hồi nhanh theo thời gian thực, ví dụ chatbot nơi người dùng muốn thấy câu trả lời xuất hiện dần để giảm cảm giác chờ đợi. Ngược lại, non-streaming phù hợp hơn khi cần kết quả hoàn chỉnh ngay từ đầu lưu log, hoặc các tác vụ backend (phân tích, tổng hợp dữ liệu) nơi trải nghiệm hiển thị không quan trọng bằng tính đầy đủ và ổn định của output.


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
