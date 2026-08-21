import gradio as gr
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import matplotlib.ticker as ticker

# ==========================================
# HÀM TÍNH TOÁN LOGIC DCA & GIẢ LẬP BIẾN ĐỘNG
# ==========================================
def simulate_investment(monthly_amount, years, inflation_rate, scenario):
    months = int(years * 12)
    time_axis = np.arange(1, months + 1)
    
    # 1. Dòng vốn gốc tích lũy qua từng tháng
    principal_history = time_axis * monthly_amount
    total_principal = monthly_amount * months

    # 2. Thiết lập tỷ suất sinh lời cơ sở (%/năm)
    annual_rates = {
        "savings": 0.055,   # Tiết kiệm: 5.5%
        "bonds_gold": 0.085,# Vàng/Trái phiếu: 8.5%
        "stocks": 0.12,     # ETF VN30: 12%
        "crypto": 0.20      # Crypto/Tăng trưởng: 20%
    }
    
    # Điều chỉnh theo kịch bản thị trường
    if scenario == "Tăng trưởng bùng nổ (Bullish)":
        rate_multipliers = {"savings": 1.0, "bonds_gold": 1.15, "stocks": 1.35, "crypto": 1.50}
        crisis_impact = False
    elif scenario == "Khủng hoảng & Suy thoái (Crisis/Bearish)":
        rate_multipliers = {"savings": 0.9, "bonds_gold": 0.95, "stocks": 0.70, "crypto": 0.40}
        crisis_impact = True
    else:  # Bình thường (Base)
        rate_multipliers = {"savings": 1.0, "bonds_gold": 1.0, "stocks": 1.0, "crypto": 1.0}
        crisis_impact = False

    # 3. Khởi tạo mảng lưu giá trị tài sản qua từng tháng
    savings_hist = np.zeros(months)
    bonds_hist = np.zeros(months)
    stocks_hist = np.zeros(months)
    crypto_hist = np.zeros(months)

    np.random.seed(42)  # Đảm bảo tính nhất quán

    crisis_start = min(24, months // 3)
    crisis_end = min(36, crisis_start + 12)

    for m in range(months):
        # Tiết kiệm
        r_sav = (annual_rates["savings"] * rate_multipliers["savings"]) / 12
        savings_hist[m] = (savings_hist[m-1] * (1 + r_sav) if m > 0 else 0) + monthly_amount

        # Vàng / Trái phiếu
        r_bonds = (annual_rates["bonds_gold"] * rate_multipliers["bonds_gold"]) / 12 + np.random.normal(0, 0.006)
        bonds_hist[m] = max(0, (bonds_hist[m-1] * (1 + r_bonds) if m > 0 else 0) + monthly_amount)

        # Cổ phiếu ETF VN30
        vol_stock = 0.035
        r_stocks = (annual_rates["stocks"] * rate_multipliers["stocks"]) / 12 + np.random.normal(0, vol_stock)
        if crisis_impact and crisis_start <= m <= crisis_end:
            r_stocks -= 0.035
        stocks_hist[m] = max(0, (stocks_hist[m-1] * (1 + r_stocks) if m > 0 else 0) + monthly_amount)

        # Crypto
        vol_crypto = 0.08
        r_crypto = (annual_rates["crypto"] * rate_multipliers["crypto"]) / 12 + np.random.normal(0, vol_crypto)
        if crisis_impact and crisis_start <= m <= crisis_end:
            r_crypto -= 0.075
        crypto_hist[m] = max(0, (crypto_hist[m-1] * (1 + r_crypto) if m > 0 else 0) + monthly_amount)

    # 4. Tính toán giá trị sau trừ Lạm phát (Real Value)
    monthly_inflation = (inflation_rate / 100) / 12
    inflation_discount = (1 + monthly_inflation) ** (-months)

    final_savings = savings_hist[-1]
    final_bonds = bonds_hist[-1]
    final_stocks = stocks_hist[-1]
    final_crypto = crypto_hist[-1]

    # Bảng tổng kết
    summary_data = [
        {
            "Kênh đầu tư": "🏦 1. Gửi tiết kiệm Ngân hàng",
            "Lợi nhuận kỳ vọng": f"{annual_rates['savings']*100:.1f}%/năm",
            "Tổng vốn gốc": f"{total_principal:,.0f} VNĐ",
            "Giá trị Danh nghĩa (Nominal)": f"{final_savings:,.0f} VNĐ",
            "Giá trị Thực tế (Sau lạm phát)": f"{final_savings * inflation_discount:,.0f} VNĐ",
            "Lãi ròng danh nghĩa": f"+{final_savings - total_principal:,.0f} VNĐ"
        },
        {
            "Kênh đầu tư": "🪙 2. Vàng / Quỹ Trái phiếu",
            "Lợi nhuận kỳ vọng": f"{annual_rates['bonds_gold']*100:.1f}%/năm",
            "Tổng vốn gốc": f"{total_principal:,.0f} VNĐ",
            "Giá trị Danh nghĩa (Nominal)": f"{final_bonds:,.0f} VNĐ",
            "Giá trị Thực tế (Sau lạm phát)": f"{final_bonds * inflation_discount:,.0f} VNĐ",
            "Lãi ròng danh nghĩa": f"+{final_bonds - total_principal:,.0f} VNĐ"
        },
        {
            "Kênh đầu tư": "📈 3. Quỹ ETF Cổ phiếu (VN30)",
            "Lợi nhuận kỳ vọng": f"{annual_rates['stocks']*100:.1f}%/năm",
            "Tổng vốn gốc": f"{total_principal:,.0f} VNĐ",
            "Giá trị Danh nghĩa (Nominal)": f"{final_stocks:,.0f} VNĐ",
            "Giá trị Thực tế (Sau lạm phát)": f"{final_stocks * inflation_discount:,.0f} VNĐ",
            "Lãi ròng danh nghĩa": f"+{final_stocks - total_principal:,.0f} VNĐ"
        },
        {
            "Kênh đầu tư": "🚀 4. Crypto / CP Tăng trưởng",
            "Lợi nhuận kỳ vọng": f"{annual_rates['crypto']*100:.1f}%/năm",
            "Tổng vốn gốc": f"{total_principal:,.0f} VNĐ",
            "Giá trị Danh nghĩa (Nominal)": f"{final_crypto:,.0f} VNĐ",
            "Giá trị Thực tế (Sau lạm phát)": f"{final_crypto * inflation_discount:,.0f} VNĐ",
            "Lãi ròng danh nghĩa": f"+{final_crypto - total_principal:,.0f} VNĐ"
        }
    ]
    summary_df = pd.DataFrame(summary_data)

    # 5. Biểu đồ đường
    fig, ax = plt.subplots(figsize=(10, 4.8), dpi=120)
    years_axis = time_axis / 12
    scale = 1_000_000
    
    ax.plot(years_axis, principal_history / scale, label="Vốn gốc nạp vào", color="#7f8c8d", linestyle="--", linewidth=2.0)
    ax.plot(years_axis, savings_hist / scale, label="Tiết kiệm (5.5%)", color="#3498db", linewidth=2.2)
    ax.plot(years_axis, bonds_hist / scale, label="Vàng/Trái phiếu (8.5%)", color="#f39c12", linewidth=2.2)
    ax.plot(years_axis, stocks_hist / scale, label="ETF Cổ phiếu VN30 (12%)", color="#27ae60", linewidth=2.5)
    ax.plot(years_axis, crypto_hist / scale, label="Crypto/Tăng trưởng (20%)", color="#8e44ad", linewidth=2.2)

    ax.set_title(f"Tăng Trưởng Tài Sản Định Kỳ (DCA) - Kịch Bản: {scenario}", fontsize=13, fontweight="bold", pad=12, color="#2c3e50")
    ax.set_xlabel("Thời gian (Năm)", fontsize=10, fontweight="bold")
    ax.set_ylabel("Giá trị tài sản (Triệu VNĐ)", fontsize=10, fontweight="bold")
    ax.legend(loc="upper left", frameon=True, fontsize=9.5)
    ax.grid(True, linestyle=":", alpha=0.6)
    ax.yaxis.set_major_formatter(ticker.FuncFormatter(lambda x, p: f"{int(x):,} tr"))
    plt.tight_layout()

    # 6. Báo cáo phân tích
    analysis_text = f"""
    ### 💡 BÁO CÁO PHÂN TÍCH TÀI CHÍNH CHUYÊN SÂU
    
    - **Tổng số vốn thực góp sau {years} năm:** **{total_principal:,.0f} VNĐ** (Mỗi tháng trích đúng {monthly_amount:,.0f} VNĐ).
    - **Tác động của Lạm phát ({inflation_rate}%/năm):** Sau {years} năm, 1 đồng trong tương lai có sức mua tương đương **{inflation_discount*100:.1f}%** so với hiện tại.
    
    #### 🌪️ Hiệu ứng Sụt giảm giá (Drawdown) & Sức mạnh của DCA:
    - Khi gặp chu kỳ suy thoái, tài sản danh nghĩa có thể bị sụt giảm $-30\%$ đến $-50\%$.
    - **Sức mạnh của DCA:** Nhờ nạp đều đặn **{monthly_amount:,.0f} VNĐ/tháng**, bạn gom được tài sản ở vùng giá đáy, giúp hạ thấp giá vốn trung bình và tối đa hóa lợi nhuận khi thị trường phục hồi.
    
    ---
    ### 🎯 GỢI Ý PHÂN BỔ DANH MỤC CHO SỐ VỐN {monthly_amount:,.0f} VNĐ/THÁNG:
    
    | Khẩu vị rủi ro | Phân bổ đề xuất hàng tháng | Mục tiêu phù hợp |
    | :--- | :--- | :--- |
    | **🛡️ An toàn (Thận trọng)** | • 6 triệu (60%) Tiết kiệm/Trái phiếu CP<br>• 3 triệu (30%) Vàng/Quỹ Trái phiếu DN<br>• 1 triệu (10%) ETF VN30 | Bảo toàn vốn, phòng thủ, an tâm tuyệt đối |
    | **⚖️ Cân bằng (Khuyến nghị 22-35 tuổi)** | • 2 triệu (20%) Tiết kiệm dự phòng<br>• 3 triệu (30%) Vàng / Trái phiếu<br>• 4 triệu (40%) Quỹ ETF Cổ phiếu VN30<br>• 1 triệu (10%) Crypto / Cổ phiếu tăng trưởng | Tối ưu hóa lãi kép, tăng trưởng tài sản bền vững |
    | **🚀 Mạo hiểm (Tăng trưởng cao)** | • 1 triệu (10%) Tiết kiệm<br>• 6 triệu (60%) Quỹ ETF / Cổ phiếu cơ bản<br>• 3 triệu (30%) Crypto (BTC/ETH) | Chấp nhận biến động lớn để đạt lợi nhuận tối đa |
    """

    return summary_df, fig, analysis_text

# ==========================================
# THIẾT KẾ GIAO DIỆN GRADIO BLOCKS
# ==========================================
custom_theme = gr.themes.Soft(
    primary_hue="emerald",
    font=[gr.themes.GoogleFont("Inter"), "sans-serif"]
)

with gr.Blocks(theme=custom_theme, title="Mô Phỏng Đầu Tư Định Kỳ DCA 10Tr/Tháng") as demo:
    gr.Markdown(
        """
        # 📈 CÔNG CỤ MÔ PHỎNG ĐẦU TƯ ĐỊNH KỲ (DCA) - 10 TRIỆU/THÁNG
        *Hoạch định tài chính cá nhân, so sánh 4 kênh đầu tư tại Việt Nam và mô phỏng tác động của lạm phát, khủng hoảng thị trường.*
        """
    )

    with gr.Row():
        with gr.Column(scale=1, variant="panel"):
            gr.Markdown("### ⚙️ Thông số đầu tư")
            
            monthly_input = gr.Number(
                value=10_000_000, 
                label="Số tiền đầu tư mỗi tháng (VNĐ)", 
                precision=0,
                interactive=False
            )
            
            years_input = gr.Slider(
                minimum=1, 
                maximum=20, 
                value=5, 
                step=1, 
                label="⏳ Số năm tích lũy"
            )
            
            inflation_input = gr.Slider(
                minimum=1.0, 
                maximum=10.0, 
                value=3.5, 
                step=0.5, 
                label="📉 Tỷ lệ Lạm phát dự kiến (%/năm)"
            )
            
            scenario_input = gr.Radio(
                choices=[
                    "Bình thường (Base)", 
                    "Tăng trưởng bùng nổ (Bullish)", 
                    "Khủng hoảng & Suy thoái (Crisis/Bearish)"
                ],
                value="Bình thường (Base)",
                label="📊 Kịch bản thị trường"
            )
            
            calc_btn = gr.Button("⚡ Tính Toán & Mô Phỏng Ngay", variant="primary", size="lg")

        with gr.Column(scale=2, variant="panel"):
            gr.Markdown("### 📊 Biểu đồ tăng trưởng tài sản theo thời gian")
            chart_output = gr.Plot(label="Biểu đồ tích lũy tài sản")

    gr.Markdown("### 📋 Bảng tổng hợp so sánh 4 kênh tài sản")
    table_output = gr.Dataframe(
        headers=["Kênh đầu tư", "Lợi nhuận kỳ vọng", "Tổng vốn gốc", "Giá trị Danh nghĩa (Nominal)", "Giá trị Thực tế (Sau lạm phát)", "Lãi ròng danh nghĩa"],
        interactive=False,
        label="Dữ liệu tài chính sau chu kỳ mô phỏng"
    )

    analysis_output = gr.Markdown()

    inputs = [monthly_input, years_input, inflation_input, scenario_input]
    outputs = [table_output, chart_output, analysis_output]

    calc_btn.click(fn=simulate_investment, inputs=inputs, outputs=outputs)
    years_input.change(fn=simulate_investment, inputs=inputs, outputs=outputs)
    inflation_input.change(fn=simulate_investment, inputs=inputs, outputs=outputs)
    scenario_input.change(fn=simulate_investment, inputs=inputs, outputs=outputs)
    demo.load(fn=simulate_investment, inputs=inputs, outputs=outputs)

if __name__ == "__main__":
    demo.launch(share=True)
