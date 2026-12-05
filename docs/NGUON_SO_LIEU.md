# Nguồn số liệu của các bảng trong báo cáo KLTN

Đối chiếu ngày 2026-12-05 với `Report/REPORT_v3.pdf`: mọi số thập phân trong từng bảng được tìm (sau khi làm tròn) trong file nguồn ghi ở
cột 3. "Đủ" = mọi số có trong nguồn, hoặc là hiệu / tổng tính từ số khác trong cùng bảng. Đường dẫn tính từ gốc repo.
`notebooks_ket_qua/` không có trong git (notebook có output và log PDF, chỉ ở máy local).

## Chương 3–7, Phụ lục B (UEMR)

| Bảng | Nội dung | File nguồn | Đối chiếu |
|---|---|---|---|
| 3.3 | dữ liệu HT-Step | `uemr/results/omni_htstep_lora/summary.json`, `notebooks_ket_qua/log/uemr_chot_01_teacher_best_A*.pdf`, `uemr/docs/uemr_chot/SO_LIEU_DU_LIEU.md` | đủ, trừ 83,21 % (xem dưới) |
| 3.4, 7.9 | kho YouCook2, số đoạn | `notebooks_ket_qua/uemr_final_benchmark.ipynb`, `uemr/results/uemr_final/bench/yc2/hf/results/inventory.json`, `hf/results/uniav_quality.json` | đủ |
| 5.1 | số vector / video | `uemr/results/uemr_final/dev/metrics.json` | đủ |
| 6.1 | tinh chỉnh OmniRetriever-HT | `uemr/results/omni_htstep_lora/{protocol,summary,chunk}.json`, `ckpt/metrics.json` | đủ |
| 6.2 | huấn luyện bộ định vị (a) | `notebooks_ket_qua/log/uemr_chot_01_train_uniav_smoke_false.pdf` | đủ |
| 7.2 | bộ định vị trước / sau đổi teacher | `uemr/results/uemr_final/uniav_best_checks.json` | đủ (56,42 = 100 − 43,58) |
| 7.3 | OmniRetriever gốc / HT | `uemr/results/omni_htstep_lora/eval/compare_pt_best.json`, `eval/bench/metrics_{pt,best}.json`; tóm tắt `docs/ket_qua/BAO_CAO_OMNI_HTSTEP_LORA.md` | đủ (42,71 = trung bình 12 hướng) |
| 7.4–7.8 | chọn tham số, bảng chính val, CI val | `uemr/results/uemr_final/dev/{metrics,pairs,groups}.json`, `tried.jsonl` | đủ |
| 7.10, B.1, B.2 | R@1 / R@5 / VCMR và CI YouCook2 | `uemr/results/uemr_final/bench/yc2/score_print.txt`; gốc: `bench/yc2/hf/results/score/{metrics,pairs,criteria}.json` | đủ |
| 7.11 | hiệu và CI val + YouCook2 | `dev/pairs.json`, `bench/yc2/score_print.txt`; dòng sau khi khoá: `uemr/results/uemr_final/bench/yc2/bao_cao_yc2/bao_cao_yc2.json` (đầu vào: `hf/results/score/ranks_U_R{6,3}.json`) | đủ |
| 7.12 | các lượt chấm benchmark | `notebooks_ket_qua/log/uemr_final_benchmark*.pdf` | đủ |
| 7.13 | chi phí phía video (val) | `uemr/results/uemr_final/dev/cost.json`, `docs/ket_qua/gop_y_result_r2.md` | đủ (121,4 / 242,8 MB = số vector × 3.584 × 2 byte) |
| 7.14 | chi phí suy luận đã đo | `notebooks_ket_qua/r2_step3_featcost_smoke_false.ipynb` (ô 6, 7, 9), `experiments/gop_y/r2/step3/{featcost,omni_text,info}.json`; dòng bộ định vị: `experiments/gop_y/cost/cost.json`; tóm tắt `docs/ket_qua/gop_y_result*.md` | đủ |
| 7.15, Hình 7.2–7.5 | bốn ví dụ YouCook2 | `uemr/results/uemr_final/bench/yc2/bao_cao_yc2/` (json + khung hình) | đủ |

## Phụ lục C (mô hình đầy đủ (f) của nhóm)

| Bảng | File nguồn | Đối chiếu |
|---|---|---|
| C.1 | dòng mAP…ArtAcc, Hai head + ridge: `docs/ket_qua/htstep_report_2311.pdf`; ridge 69,52 / 60,00: `experiments/runs/DESKTOP-8PSQBN9-20261115-185351.json` | **thiếu nguồn**: 64,86 / 67,22 (segment-wise), 64,14 / 68,90 (point-wise), 69,00 (hai head ghép) |
| C.2 | dòng 600 / 510 video: `docs/ket_qua/htstep_report_2311.pdf`; hai dòng "cùng giao thức": `experiments/gop_y/runs/{aft_like,full}/eval.json` | đủ trong bảng; **thiếu nguồn** cho 29,92 (full match, 600 video) ở đoạn văn |
| C.3 | (a) `…20261114-233215.json`, (b) `…20261115-010854.json`, (c) `…20261115-094337.json`, (g) `…20261115-185351.json` (thư mục `experiments/runs/`); (e) / (f): `htstep_report_2311.pdf` | **thiếu log của (d)** (68,41; 65,81 / 67,63 chỉ có trong `docs/report.md`) và log lượt (f) = run14 |
| C.4 | 49,28: `…20261108-003611.json`; 70,58, 71,12: `…20261108-230041.json`; 69,52: `…20261115-185351.json` | **thiếu nguồn**: 67,77 (trung bình trong đoạn), 52,76 (nearest neighbor) |
| C.5 (đoạn seed) | `docs/ket_qua/htstep_report_2311.pdf` | đủ |
| C.5 (ablation phương thức / nhiệm vụ), C.6 | `experiments/gop_y/runs/*/eval.json`, `train.log` (notebook `notebooks/gop_y/bo_sung_gop_y.ipynb`), `experiments/gop_y/summary.md`, `data_stats.json` | đủ (13,12 / 4,72 / 3,04 là hiệu; 20,14 / 59,61 lấy từ Bảng 7.2) |

## Chưa có file nguồn

Tạo lại được mà không train: `notebooks/gop_y/bo_sung_nguon.ipynb` (phần B: 83,21 %; phần C: mục 7.5.3; phần A: Bảng C.4, có mốc 69,52).
Các số còn lại của Phụ lục C cần checkpoint run14 hoặc checkpoint (d), hiện không có.

- **Mục 7.5.3, phân tích recipe trên YouCook2** (1.500 / 1.500 video trùng, hiệu −2,94 / −1,98 / −1,61): không có `recipe_yc2.json` trên máy lẫn trên HF
  `GraceFeel/uemr-bench-yc2` (đã kiểm 2026-12-05). Code: `uemr/uemr_htstep/recipe_yc2.py`. Đầu ra ở `/content/recipe_yc2/` của lượt Colab ngày 2026-11-23.
- **83,21 % câu val có câu chữ xuất hiện ở ≥ 2 video** (3.3, 5.x, 7.x): chỉ có trong `docs/KET_QUA_UEMR.md`, không có file đầu ra của script.
  Tính lại được từ `datasets/annotations.json` (2.990 câu, 930 câu chữ khác nhau).
- **Phụ lục C**: các số ghi "thiếu nguồn" ở trên là của nhóm, không có log trong `experiments/runs/`.
- File thô tải từ HF (bản nhỏ, không có checkpoint / vector): `uemr/results/uemr_final/bench/yc2/hf/` (từ `GraceFeel/uemr-bench-yc2`, `yc2/`),
  `experiments/gop_y/` (từ `GraceFeel/uemr-gop-y`). Hai repo HF này riêng tư.
