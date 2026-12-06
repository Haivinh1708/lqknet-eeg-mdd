# LQKNET: phân loại trầm cảm từ EEG

Đồ án học phần **Học máy ứng dụng**, nhóm 1 (giảng viên hướng dẫn: Đỗ Ngọc Minh).

LQKNET phân loại người mắc rối loạn trầm cảm chủ yếu (MDD) và người khỏe mạnh (H) từ EEG trạng thái nghỉ, và kết luận ở **cấp người** chứ không theo từng đoạn tín hiệu. Mô hình kết hợp 4 nhóm đặc trưng:

- topomap đa dải tần
- bất đối xứng bán cầu
- kết nối và độ phức tạp tín hiệu
- đặc trưng đa tạp Riemann và coherence ảo (iCoh)

Các cửa sổ 8 giây của cùng một người được gộp lại bằng học đa thể hiện (MIL) có cổng chú ý, có tính đến trạng thái ghi (nhắm mắt EC hay mở mắt EO).

| Giao thức | Accuracy | F1 | AUROC | Đúng |
|---|---|---|---|---|
| 5-fold CV | 93,44% | 93,94% | 95,15% | 57/61 |
| LOSO | 95,08% | 95,38% | 97,20% | 58/61 |

Bộ dữ liệu: [MDD Patients and Healthy Controls EEG Data (Mumtaz), Figshare 4244171](https://figshare.com/articles/dataset/EEG_Data_New/4244171). Dữ liệu không được kèm trong repo này.

## Cấu trúc thư mục

```
simulation/index.html        Trang mô phỏng: kéo thả bệnh nhân, xem pipeline và kết quả
report/baocao.tex            Báo cáo theo mẫu IEEE (biên dịch bằng XeLaTeX)
report/baocao.pdf            Bản PDF đã biên dịch
report/figs/                 Hình dùng trong báo cáo
report/figs/make_cm_grid.py  Script vẽ lại hình ma trận nhầm lẫn của 5 mô hình
report/*.csv                 Kết quả gốc: so sánh baseline và ablation
docs/                        Danh sách thông tin cần bổ sung cho báo cáo
```

## Trang mô phỏng

Mở `simulation/index.html` bằng Chrome hoặc Edge. Trang không cần cài đặt và chạy được khi không có mạng (lúc đó phông chữ được thay bằng phông hệ thống).

- Lần mở đầu tiên có hướng dẫn 9 bước, kèm con trỏ minh họa thao tác kéo thả.
- Kéo một thẻ bệnh nhân vào máy phân tích để xem 5 bước: tiền xử lý → cắt cửa sổ 8 giây → trích đặc trưng → MIL gộp → kết luận.
- Mục **Phân tích tổng quan** cho biết hệ thống đo bằng cách nào và 5 dấu hiệu cho thấy kết quả có thể sai.
- Nút **Chạy cả 61 người** tái hiện ma trận nhầm lẫn LOSO (27 / 2 / 1 / 31).

> **Lưu ý:** đây là mô phỏng phục vụ trình bày. 61 hồ sơ, tín hiệu, topomap và xác suất từng người là dữ liệu minh họa, được dựng sao cho khớp ma trận nhầm lẫn LOSO đã báo cáo. Trang không chạy model thật và không dùng để chẩn đoán. Khi có code và file dự đoán cấp người, có thể thay mảng dữ liệu `P` trong script bằng xác suất thật.

## Biên dịch báo cáo

Báo cáo cần **XeLaTeX** để hiển thị tiếng Việt với phông TeX Gyre Termes.

```bash
cd report
latexmk -xelatex baocao.tex
```

Trên Overleaf: Menu → Compiler → XeLaTeX.

## Đóng góp

1. Tạo nhánh mới từ `main`, ví dụ `git checkout -b sua-bao-cao`.
2. Commit thay đổi, mỗi commit một ý.
3. Mở Pull Request và nhờ một thành viên khác xem trước khi merge.

Những phần còn thiếu được liệt kê trong `docs/can-gui-de-hoan-thien-bao-cao.md`.

## Thành viên

- Lê Quang Khải
- Đào Hải Vinh
- Nguyễn Thành Long

## Giấy phép

[MIT](LICENSE)
