# Cần gửi để hoàn thiện báo cáo LQKNET

Báo cáo đã có đủ kết quả. Các mục dưới đây giúp phần phương pháp và kết luận chặt chẽ hơn.

---

## 1. File dự đoán cấp người (quan trọng nhất)

File CSV, mỗi dòng là một người:

| subject_id | protocol | condition | label | p_MDD |
|---|---|---|---|---|
| MDD_S1 | LOSO | ALL | 1 | 0.93 |
| H_S1 | LOSO | ALL | 0 | 0.12 |
| ... | ... | ... | ... | ... |

- `protocol`: LOSO hoặc CV5
- `condition`: EC, EO hoặc ALL
- `label`: 1 = MDD, 0 = H
- `p_MDD`: xác suất mô hình dự đoán là MDD

**Tối thiểu:** LQKNET và MLP. **Tốt nhất:** cả 5 mô hình.

→ Dùng để vẽ đường ROC thật và kiểm định McNemar/DeLong giữa LQKNET và MLP.

---

## 2. Thông số huấn luyện và xử lý

### LQKNET
- [ ] Optimizer, learning rate, weight decay
- [ ] Batch size, số epoch, early stopping (theo tiêu chí gì)
- [ ] Giá trị λ_w và λ_aux trong hàm mất mát
- [ ] Seed
- [ ] Số tham số của mô hình, GPU dùng, thời gian train mỗi fold

### Tiền xử lý
- [ ] Tần số lấy mẫu, có resample không, tham chiếu (reference)
- [ ] Tham số ASR (ngưỡng cutoff)
- [ ] Số thành phần ICA bị loại trung bình mỗi bản ghi
- [ ] Cách tính PSD (Welch? độ dài đoạn, overlap)
- [ ] Cách nội suy topomap 32×32 (MNE, cubic, …)

### Đặc trưng
- [ ] 6 ma trận kết nối 19×19 là gì (6 dải tần hay 6 độ đo?)
- [ ] 95 đặc trưng độ phức tạp gồm những gì (Hjorth, entropy, fractal…)

### Baseline
- [ ] Random Forest, MLP: đầu vào là gì, siêu tham số chính
- [ ] MCTNet: tên đầy đủ và bài báo gốc
- [ ] ResNet-34: pretrained ImageNet hay train từ đầu
- [ ] Cách gộp dự đoán từ cửa sổ về cấp người (vote đa số hay trung bình xác suất)

---

## 3. Trả lời nhanh 4 câu (mỗi câu một dòng)

1. Scaler/chuẩn hóa và ma trận tham chiếu C_ref được fit **trên tập train của từng fold** hay **trên toàn bộ dữ liệu**?
   → Trả lời:
2. Siêu tham số được chọn bằng **tập validation riêng** hay **chỉnh theo kết quả test**?
   → Trả lời:
3. Có chạy nhiều seed không? Nếu có thì kết quả là trung bình ± độ lệch chuẩn bao nhiêu?
   → Trả lời:
4. Dữ liệu có 114 bản ghi nhưng chỉ dùng 111 (EC 55 + EO 56). 3 bản ghi bị loại vì lý do gì?
   → Trả lời:

---

## 4. Tùy chọn (có thì gửi, không có thì để ở phần hướng phát triển)

- [ ] Ablation bỏ riêng từng nhánh của Module 3 (chỉ bỏ Conn/Comp, hoặc chỉ bỏ Riem/iCoh)
- [ ] Thí nghiệm chéo: train EC → test EO và train EO → test EC
- [ ] Trọng số chú ý α_k, giá trị các cổng σ(g) và trọng số hợp nhất w_m sau khi train
- [ ] Topomap trung bình của nhóm MDD so với nhóm H

---

## Thông tin cần xác nhận trong báo cáo hiện tại

- [ ] Đơn vị: "Trường Đại học Công nghệ, ĐHQGHN", có đúng không?
- [ ] M3 = M2 + Module 3 (Conn/Comp + Riem/iCoh) + hợp nhất logit, có đúng không?
- [ ] Số chiều đặc trưng: 1 140 = 6 × 190, 855 = 171 cặp kênh × 5 dải, 95 = 5 × 19, có đúng không?
