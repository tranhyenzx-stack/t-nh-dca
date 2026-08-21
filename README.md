# 📈 Mô Phỏng Đầu Tư Định Kỳ (DCA) - 10 Triệu VNĐ / Tháng

Ứng dụng Web Interactive xây dựng bằng **Python & Gradio** giúp hoạch định tài chính cá nhân, mô phỏng chiến lược tích lũy bình quân giá (Dollar-Cost Averaging - DCA) với số vốn cố định **10.000.000 VNĐ / tháng** trên 4 kênh tài sản phổ biến tại thị trường Việt Nam.

---

## ✨ Tính Năng Nổi Bật

- 🏦 **So sánh 4 kênh tài sản chủ chốt tại Việt Nam:**
  1. Gửi tiết kiệm Ngân hàng ($5.5\%/\text{năm}$).
  2. Vàng vật chất / Quỹ mở Trái phiếu ($8.5\%/\text{năm}$).
  3. Quỹ chỉ số Cổ phiếu ETF VN30 ($12.0\%/\text{năm}$).
  4. Crypto (Bitcoin/Ethereum) / Cổ phiếu tăng trưởng ($20.0\%/\text{năm}$).
- 📉 **Mô phỏng Lạm phát & Giá trị thực tế:** So sánh giá trị danh nghĩa (Nominal) với sức mua thực tế sau khi chiết khấu theo tỷ lệ lạm phát kỳ vọng.
- 🌪️ **Giả lập Khủng hoảng & Biến động ngẫu nhiên (Random Walk):** Mô phỏng hiện tượng sụt giảm giá (Drawdown $-30\%$ đến $-50\%$) và minh họa sức mạnh của việc bình quân giá đáy khi thị trường phục hồi.
- 📊 **Biểu đồ trực quan Matplotlib:** Trực quan hóa lộ trình tích lũy vốn gốc và tăng trưởng tài sản theo từng tháng.
- 🎯 **Gợi ý phân bổ danh mục (Asset Allocation):** Tư vấn chiến lược phân bổ 10 triệu/tháng theo 3 khẩu vị rủi ro: An toàn, Cân bằng và Mạo hiểm.

---

## 🚀 Cài Đặt & Chạy Cục Bộ (Local)

1. Clone repository về máy:
```bash
git clone https://github.com/<YOUR_USERNAME>/dca-investment-simulator.git
cd dca-investment-simulator
```

2. Cài đặt các thư viện cần thiết:
```bash
pip install -r requirements.txt
```

3. Khởi chạy ứng dụng:
```bash
python app.py
```

---

## 🌐 Chạy Trực Tiếp Trên Google Colab

Bạn có thể chạy toàn bộ ứng dụng trên Google Colab chỉ với 2 dòng lệnh:
```python
!pip install -q gradio pandas matplotlib numpy
!python app.py
```
Ứng dụng sẽ tự động sinh đường link công khai `https://xxxx.gradio.live` để bạn truy cập và chia sẻ ngay.

---

## 📄 Giấy phép
Dự án được phân phối theo giấy phép MIT License.
