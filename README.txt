NHÓM 11 - GLOBAL MOBILE APP MARKET INTELLIGENCE
=================================================

1. TÊN ĐỀ TÀI
--------------
Phân tích và sử dụng học máy trong nghiên cứu thị trường ứng dụng di động toàn cầu, hỗ trợ quyết định Marketing.

Mã lớp học phần: 26C1INF50909802
Học phần: Cấu trúc và Cơ sở dữ liệu
Nhóm: 11

2. TÓM TẮT ĐỀ TÀI
-----------------
Đề tài phân tích thị trường ứng dụng di động trên Apple App Store kết hợp dữ liệu World Development Indicators (World Bank) tại 10 quốc gia. Nhóm sử dụng Python để thu thập, làm sạch, kết hợp và phân tích dữ liệu, sau đó áp dụng các kỹ thuật trực quan hóa và học máy nhằm hỗ trợ quyết định Marketing.

Bộ dữ liệu gốc gồm 6.948 bản ghi Apple App Store và 60 bản ghi World Bank. Sau khi làm sạch và loại trùng theo cặp ứng dụng-quốc gia, dữ liệu phân tích chính còn 6.589 dòng. Các nội dung chính gồm:
- Thu thập dữ liệu từ Apple iTunes Search API và World Bank Data360.
- Làm sạch, chuẩn hóa, ghép dữ liệu và tạo các biến phân tích Marketing.
- Phân tích khám phá và trực quan hóa mức độ tương tác, hình thức free/paid và cơ hội thị trường.
- Xây dựng mô hình phân cụm, phân lớp và hồi quy để hỗ trợ phân khúc và ước lượng kết quả ứng dụng.

Dữ liệu mặc định sử dụng snapshot ngày 17/12/2026 để đảm bảo khả năng tái lập. RANDOM_STATE = 42 được dùng xuyên suốt các bước có yếu tố ngẫu nhiên.

3. PHÂN CÔNG CÔNG VIỆC
----------------------
Nội dung phân công chuyên môn của nhóm được giữ nguyên:
- Nguyễn Kỳ Duyên: Phân cụm và phân lớp.
- Hồng Mai: Làm sạch và phát hiện 3 EDA đắt giá nhất.
- Trần Anh Quân: Thu thập dữ liệu.
- Phạm Anh Thư: Hồi quy, đưa khuyến nghị và hạn chế.

Phân công phụ trách các notebook trong bộ nộp:
- 01_thu_thap.ipynb (CLO2): Trần Anh Quân phụ trách chính.
- 02_lam_sach.ipynb (CLO3): Hồng Mai phụ trách chính.
- 03_eda_truc_quan.ipynb (CLO4): Nguyễn Kỳ Duyên phụ trách chính, Hồng Mai hỗ trợ.
- 04_mo_hinh.ipynb (CLO5): Phạm Anh Thư phụ trách chính, Nguyễn Kỳ Duyên hỗ trợ.

4. CẤU TRÚC THƯ MỤC
-------------------
Nhom11_TieuLuan/
|-- README.txt
|-- requirements.txt
|-- utils.py
|-- 01_thu_thap.ipynb
|-- 02_lam_sach.ipynb
|-- 03_eda_truc_quan.ipynb
|-- 04_mo_hinh.ipynb
|-- data/
|   |-- raw/
|   |   |-- apple_apps_2026-12-17.csv
|   |   |-- worldbank_2026-12-17.csv
|   |   `-- collection_summary.csv
|   `-- processed/
|       |-- mobile_app_clean.csv
|       |-- market_summary.csv
|       |-- cleaning_log.csv
|       |-- missing_before.csv
|       |-- missing_after.csv
|       |-- category_summary.csv
|       |-- pricing_summary.csv
|       `-- digital_market.csv
|-- charts/          (được tạo khi chạy notebook 03)
`-- results/         (được tạo khi chạy notebook 04)

5. THỨ TỰ NOTEBOOK VÀ MỤC TIÊU
------------------------------
1) 01_thu_thap.ipynb - CLO2
   Đọc snapshot hoặc gọi API trực tiếp, kiểm tra dữ liệu nguồn và lưu dữ liệu raw.

2) 02_lam_sach.ipynb - CLO3
   Chuẩn hóa dữ liệu, loại trùng, ghép Apple + World Bank, tạo biến và lưu dữ liệu processed.

3) 03_eda_truc_quan.ipynb - CLO4
   Thực hiện EDA, tạo biểu đồ và các bảng tổng hợp phục vụ trả lời câu hỏi phân tích.

4) 04_mo_hinh.ipynb - CLO5
   Thực hiện phân cụm, phân lớp và hồi quy; đánh giá mô hình và lưu kết quả.

Mỗi notebook được thiết kế để đọc input từ thư mục data/ thay vì phụ thuộc biến còn lưu trong RAM từ notebook trước. Vì vậy có thể mở và kiểm tra từng notebook riêng biệt khi các file input kèm theo vẫn còn nguyên.

6. CÁCH CÀI ĐẶT VÀ CHẠY
-----------------------
Cài thư viện:
    pip install -r requirements.txt

Thứ tự chạy khuyến nghị:
    01_thu_thap.ipynb
    02_lam_sach.ipynb
    03_eda_truc_quan.ipynb
    04_mo_hinh.ipynb

Bản ZIP này đã được chạy toàn bộ notebook và lưu output trực tiếp trong các file .ipynb. Khi mở notebook, kết quả đã hiển thị sẵn. Có thể chọn Run All để kiểm tra lại.

7. DỮ LIỆU VÀ KHẢ NĂNG TÁI LẬP
-------------------------------
- Snapshot Apple: 17/12/2026.
- Snapshot World Bank: 17/12/2026; WDI tham chiếu năm 2023.
- RANDOM_STATE = 42.
- Notebook 01 mặc định dùng snapshot local (REFRESH_DATA = False), do đó không cần Internet để tái lập bộ dữ liệu đã nộp.
- Nếu đổi REFRESH_DATA = True, notebook 01 sẽ gọi API và kết quả có thể thay đổi theo thời điểm chạy.

8. FILE DÙNG CHUNG
------------------
utils.py chứa các hàm dùng chung có docstring, bao gồm gọi API, thu thập World Bank, ghi nhật ký làm sạch, lập bảng missing, chuẩn bị dữ liệu, chia tập train/validation/test và các hàm đánh giá mô hình.

requirements.txt cố định các thư viện chính để giảm khác biệt môi trường khi chạy lại bài.
