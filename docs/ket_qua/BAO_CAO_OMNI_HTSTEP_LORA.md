# Báo cáo: Omni LoRA trên HT-Step, so sánh pt với best

Nguồn số liệu: output của ô 7 và ô 8 trong notebook train (`D:\Học\KL\log.md`). Thư mục chạy trên Drive là
`/content/drive/MyDrive/omniretriever/htstep_lora/lora_bs32`, file `eval/compare_pt_best.json` và
`eval/bench/metrics_best.json`. Code ở repo `Omni-fix`, nhánh `htstep_lora`.

- **pt**: model gốc, chưa train LoRA.
- **best**: checkpoint LoRA được chọn theo R@1 T→AV trên `val_seen` (theo spec `OMNI_HTSTEP_LORA_COLAB.md`).

Báo cáo này chỉ ghi những gì log và code cho thấy. Phần nào chưa đo thì ghi là chưa đo.

---

## 1. Kiểm tra pipeline

| Kiểm tra | Kết quả |
|---|---|
| Chấm lại pt ở ô 8 so với bước 0 lúc train (t2v R@1) | 7.16 và 7.16, khớp nhau |
| Số lỗi khi chấm (`lỗi`) | 0 |
| Cảnh báo `beats.encoder.pos_conv.0.weight_g/weight_v newly initialized` khi load | Vô hại: [htstep_common.py:60](../../Code/Omni/Omni-fix/scripts/htstep_common.py) nạp lại toàn bộ BEATs từ checkpoint riêng bằng `load_state_dict` (strict) ngay sau đó |
| Số best của bench ở ô 8 so với ô 7 | Khớp (ví dụ t2v 44.70 và 0.4470) |

Có một chỗ lệch nhỏ chưa tìm nguyên nhân. Bảng ở ô 8 ghi t2v R@10 pt là 32.71, còn phần bootstrap ghi 32.68. Tương tự,
v2t R@10 best là 65.05 so với 65.02. Hai phần tính rank bằng hai hàm khác nhau: bảng dùng `all_metrics`, bootstrap dùng
`per_query_rank`. Lệch khoảng 0.03 điểm nên không đổi kết luận. Khi báo cáo, chỉ nên lấy số từ một nguồn.

## 2. HT-Step `val_seen` (N = 2990, giao thức đường chéo N → N)

| Chiều | Chỉ số | pt | best |
|---|---|---|---|
| T→AV | R@1 | 7.16 | 14.45 |
| T→AV | R@5 | 22.04 | 43.14 |
| T→AV | R@10 | 32.71 | 58.70 |
| T→AV | NDCG@10 | 18.05 | 34.18 |
| T→AV | R@1_multi | 28.59 | 55.02 |
| AV→T | R@1 | 21.97 | 40.17 |
| AV→T | R@5 | 31.81 | 53.85 |
| AV→T | R@10 | 40.80 | 65.05 |
| AV→T | NDCG@10 | 29.57 | 50.63 |
| AV→T | R@1_multi | 21.97 | 40.17 |

Paired bootstrap (`scripts/compare_htstep.py`) lấy mẫu lại tập query 2000 lần (seed 0) và giữ nguyên gallery. Bảng dưới
ghi hiệu best − pt kèm CI 95 %:

| Chiều | Chỉ số | Hiệu | CI 95 % |
|---|---|---|---|
| t2v | R@1 | +7.29 | [+5.95, +8.66] |
| t2v | R@5 | +21.10 | [+19.30, +22.91] |
| t2v | R@10 | +26.02 | [+24.05, +27.83] |
| t2v | MRR | +12.95 | [+11.82, +14.15] |
| v2t | R@1 | +18.19 | [+16.32, +20.07] |
| v2t | R@5 | +22.04 | [+20.20, +23.95] |
| v2t | R@10 | +24.21 | [+22.37, +26.09] |
| v2t | MRR | +19.86 | [+18.27, +21.46] |

Cả 8 khoảng CI đều không chứa 0.

**Ghi chú về R@1_multi** (rút ra từ code `retrieval_eval.py`):
- Với R@1_multi, top-1 được tính là đúng nếu có cùng câu bước với query, kể cả khi đó là clip của video khác.
- Ở T→AV, R@1_multi (55.02) cao hơn nhiều so với R@1 (14.45). Như vậy, phần lớn các lần top-1 "sai" theo đường chéo
  thực ra là một clip có cùng câu bước.
- Ở AV→T, R@1_multi bằng R@1. Lý do: các câu giống hệt nhau cho embedding text giống hệt nhau. `per_query_rank` chỉ đếm
  những phần tử có điểm lớn hơn hẳn đáp án, nên khi hòa điểm đáp án vẫn đứng hạng 1. Vì vậy R@1 của AV→T vốn đã tính
  các câu trùng là đúng.

## 3. OmniRetriever-Bench, 12 hướng, R@1 (N = 3510)

Bài báo dùng N = 3782, nên không so trực tiếp các số này với bài báo được.

| Hướng | pt | best | Hiệu | Hiệu tương đối |
|---|---|---|---|---|
| t2v | 64.64 | 44.70 | −19.94 | −30.8 % |
| v2t | 65.87 | 50.23 | −15.64 | −23.7 % |
| t2a | 11.40 | 8.83 | −2.57 | −22.5 % |
| a2t | 12.88 | 8.52 | −4.36 | −33.9 % |
| v2a | 26.24 | 17.04 | −9.20 | −35.1 % |
| a2v | 25.87 | 13.87 | −12.00 | −46.4 % |
| t2av | 58.86 | 44.99 | −13.87 | −23.6 % |
| av2t | 65.10 | 48.77 | −16.33 | −25.1 % |
| a2tv | 23.53 | 15.98 | −7.55 | −32.1 % |
| tv2a | 24.33 | 18.18 | −6.15 | −25.3 % |
| v2at | 65.10 | 53.79 | −11.31 | −17.4 % |
| at2v | 68.66 | 52.31 | −16.35 | −23.8 % |
| **AVG đơn (6 hướng)** | 34.48 | 23.87 | −10.61 | |
| **AVG kép (6 hướng)** | 50.93 | 39.00 | −11.93 | |
| **AVG 12 hướng** | 42.71 | 31.43 | −11.28 | |

Số trung bình của best lấy từ ô 7. Số trung bình của pt do tôi tính từ 12 giá trị pt ở ô 8. Bench chưa có bootstrap,
nên chưa có CI cho các hiệu này.

---

## 4. Kết quả chứng minh được gì

1. **LoRA trên HT-Step cải thiện retrieval trên `val_seen` ở cả hai chiều.** Mức cải thiện có ý nghĩa thống kê: CI 95 %
   của cả 8 chỉ số đều không chứa 0. R@1 T→AV tăng khoảng gấp đôi (7.16 → 14.45), R@1 AV→T tăng khoảng 1.8 lần
   (21.97 → 40.17).
2. **Trên OmniRetriever-Bench, best thấp hơn pt ở cả 12/12 hướng.** AVG 12 hướng giảm 11.28 điểm R@1. Mức giảm tương đối
   từ 17 % đến 46 %. Hướng giảm nhiều nhất theo tỉ lệ là a2v (−46.4 %), hướng giảm ít nhất là v2at (−17.4 %). Như vậy
   checkpoint best đã mất một phần năng lực retrieval trên bộ test chung.
3. **Pipeline chấm điểm nhất quán:** pt đo lại khớp với bước 0, và số lỗi bằng 0.

## 5. Kết quả chưa chứng minh được gì

- **Mức tăng trên `val_seen` có thể hơi lạc quan.** Checkpoint best được chọn trên chính `val_seen`, và spec ghi rõ
  "Không tách dev". Chưa có tập test riêng của HT-Step để kiểm tra khách quan hơn.
- **Nguyên nhân bench giảm chưa được xác định.** Chưa có ablation nào, ví dụ đổi LR, số bước, rank, hay trộn thêm dữ liệu
  chung. Việc theo dõi bench trong lúc train đã bị bỏ (commit `22e9d0e`, vì decord treo), nên cũng chưa biết bench bắt đầu
  giảm từ bước nào.
- **Mức giảm trên bench chưa có kiểm định thống kê.** Mức giảm lớn và cùng chiều ở cả 12 hướng, nhưng chưa có CI.
- **Chưa biết embedding best có giúp bài toán downstream không** (ví dụ UEMR với `omni_step_emb_best.npz`), vì chưa đo.
- **Không so được với số của bài báo**, vì N của bench khác nhau (3510 so với 3782).

---

## 6. Đặt cạnh fine-tune YouCook2 (mức tăng so với pt)

Bảng này đặt hai lần fine-tune cạnh nhau, mỗi lần so với pt **trên bộ dữ liệu của chính nó**. Chiều T→AV, chấm theo đường
chéo (mỗi câu tìm đúng clip của nó). YouCook2 có gallery 3030 clip, HT-Step có gallery 2990 clip. Checkpoint YouCook2 là
`checkpoint-1948` (ft).

| Chỉ số | YouCook2 pt → ft | Tăng | Gấp | HT-Step pt → best | Tăng | Gấp |
|---|---|---|---|---|---|---|
| R@1 | 22.41 → 35.64 | +13.23 | ×1.59 | 7.16 → 14.45 | +7.29 | ×2.02 |
| R@5 | 49.21 → 65.68 | +16.47 | ×1.33 | 22.04 → 43.14 | +21.10 | ×1.96 |
| R@10 | 61.02 → 75.91 | +14.89 | ×1.24 | 32.68 → 58.70 | +26.02 | ×1.80 |
| MRR | 34.86 → 49.21 | +14.35 | ×1.41 | 15.21 → 28.16 | +12.95 | ×1.85 |

Cột "Tăng" và "Gấp" của YouCook2 được tính từ các số nguồn. Số HT-Step lấy từ phần bootstrap ở mục 2, nên R@10 của pt là
32.68 chứ không phải 32.71.

**Nguồn số YouCook2:**

| Số liệu | File |
|---|---|
| pt: R@1, R@5, R@10, MRR | `Code/Fushion/notebooks/log/omni/new_log_pt.ipynb`, dòng `[sanity] text->clip (eval gallery 3030)` |
| ft: R@1, R@5, R@10, MRR | `Code/Fushion/notebooks/log/omni/new_log_ft.ipynb`, dòng `[sanity] text->clip (eval gallery 3030)` |
| R@1, R@5, R@10 của cả pt và ft (đối chiếu, khớp với hai log trên) | `Result/uemr/YouCook_2/BAO_CAO_UEMR_YC2.md`, mục 6.9 |
| exact-caption@1 và event R@1 (gallery 3803) | `Code/Fushion/notebooks/log/omni/new_log_pt.ipynb`, bảng của cell 16; cũng có ở `Result/_to_delete/notebooks/log/omni/NHAN_XET_KET_QUA.md`, mục 2.2 |
| Chọn `checkpoint-1948` trên dev | `Code/Fushion/notebooks/log/uemr/omni_chon_checkpoint_dev_B3.md` |
| lr, batch của lần train YouCook2 | `Code/Omni/log.md`, dòng lệnh train |

**Những gì bảng cho thấy:**
- Sau train, YouCook2 có điểm cao hơn HT-Step ở cả 4 chỉ số.
- Tính theo điểm tăng thêm, YouCook2 hơn ở R@1 và MRR, HT-Step hơn ở R@5 và R@10.
- Tính theo tỉ lệ, HT-Step tăng nhiều hơn ở cả 4 chỉ số. R@1 của pt trên HT-Step thấp hơn trên YouCook2 (7.16 so với 22.41).

**Những gì bảng không chứng minh được:**
- **Không kết luận được model nào tốt hơn**, vì hai model chưa được chấm trên cùng một bộ test.
- **Hai lần train khác cấu hình** (YouCook2: lr 5e-5, batch 8; HT-Step: lr 1e-4, batch hiệu dụng 32), nên không thể quy chênh lệch
  mức tăng cho riêng dữ liệu.
- **Mức độ trùng câu khác nhau giữa hai bộ.** Ở HT-Step, R@1_multi là 55.02 và R@1 là 14.45, chênh 40.57 điểm (gallery 2990). Ở
  YouCook2, exact-caption@1 là 33.07 và event R@1 là 32.38, chênh 0.69 điểm (gallery 3803). Hai cách đếm này không hoàn toàn
  giống nhau: YouCook2 so caption sau khi chuyển chữ thường và bỏ dấu câu, HT-Step so nguyên chuỗi.
- **Cách chọn checkpoint khác nhau.** YouCook2 chọn trên dev riêng rồi chấm val. HT-Step chọn trên chính `val_seen` (xem mục 5).
- **Chưa có số `checkpoint-1948` trên OmniRetriever-Bench** trong các log ở máy, nên chưa biết fine-tune YouCook2 có giảm trên
  bench như HT-Step không.
- **Chưa có CI cho mức tăng của YouCook2**, và không tìm thấy số AV→T của YouCook2 trong các log ở máy.
