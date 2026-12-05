# Kết quả vòng 2 (PAPER_SUA_VONG2_BRIEF.md)

Quy ước: mỗi số có nguồn (tệp thô, commit, checkpoint). Ô nào chưa có số ghi "chờ".

## Bước 0 — Teacher

### 0a. Một tên trong bài (xong)

Commit `d21e004` trên nhánh `uemr-paper` (repo `Report/Bao/UEMR`, chưa push; nhánh đã bỏ theo dõi `origin/main`).

- `.tex`: mọi chỗ nói về teacher đều là "OmniRetriever-HT". "OmniRetriever" không kèm "-HT" chỉ còn ở những chỗ nói về mô hình gốc [10]: Mục I (dòng 62), Mục II (dòng 80), Bảng `tab:ret_omni` ("OmniRetriever gốc") và tài liệu [10].
- Hình 1: `fig_teaser.pdf` do matplotlib xuất ngày 15/11 và không có script trong máy. Ba nhãn "Teacher (OmniRetriever, 7B)" được xoá khỏi content stream của PDF (perl, rồi dựng lại bảng xref). `htstep_paper.tex` vẽ lại nhãn "Teacher (OmniRetriever-HT, 7B)" bằng TikZ với cùng font (Times 6pt), màu xám 0,267 và cùng baseline (y = 77,18 pt). Ảnh dựng lại khớp nhãn "Student"; pdftotext chỉ còn nhãn mới.
- Hình 4: `fig_heads.tex` dòng 71: "distillation from OmniRetriever-HT".
- Không còn câu nào nói (f) và (a) dùng hai teacher khác nhau. Dòng 450 ghi: "Cả hai dùng cùng teacher OmniRetriever-HT".
- PDF 13 trang, không lỗi, không overfull.
- **Quyết định của người dùng (03/12):** không chạy lại Bảng V và Bảng VI, không ghi checkpoint trong bài; bài chỉ gọi teacher là OmniRetriever-HT. Đã làm:
  - Mục III-A: "Mọi cấu hình trong bài, ở cả Mục IV lẫn Mục V, đều được chưng cất từ OmniRetriever-HT."
  - Mục IV-H và chú thích Bảng V: bỏ câu về step 1014 / 5.465 / 179 video. Ghi lại rằng OmniCosC và OmniR@1 chỉ tính trên 1.080 đoạn GT có teacher embedding, còn mAP, Acc, ArtAcc tính trên cả 512 video. Bỏ câu so hai cột này với Bảng II và Bảng IV.
  - Nguồn của số 1.080:
    - `docs/experiments_report.md:236` (UEMR): "1080 đoạn GT val";
    - `Report/CHANGELOG_BAO_CAO.md:139`;
    - kiểm số học: cả 9 giá trị OmniR@1 của Bảng V (`result.md` ô 10) đều bằng k / 1.080 với k nguyên (71,76 = 775/1.080; 39,44 = 426/1.080; 32,87 = 355/1.080; …).
  - Dòng (f) của Bảng V giữ nguyên.
  - Thư, B1: bỏ "mọi dòng của Bảng V". Câu mới: "Các mô hình ở Bảng II–IV, gồm (f) và (a)–(g), cùng bộ định vị (a) ở Mục V, đều được chưng cất từ OmniRetriever-HT"; câu "ghi rõ mọi cấu hình dùng chung teacher này" đổi theo III-A.

### 0b. Bằng chứng teacher theo từng lượt

| Lượt trong bài | Code | Bộ teacher | Bằng chứng |
|---|---|---|---|
| (f) Bảng II, (a)–(g) Bảng IV (run1…run15) | (f) = run14 `e790d42`; (a) = run1 `2d7b8f9` | `GraceFeel/htstep-omni-av-best` (OmniRetriever-HT best, step 2704) | `datasets/validation_report.json`, commit `2d7b8f9` (14/11 23:11, "validation report with val_seen k400 and the omni-av-best teacher"): train omni 5.431, val omni 510. Bộ cũ có 5.465 / 179. Mọi OmniR@1 của run1–run14 và của (a)–(g) có dạng k / 2.990; bộ cũ chỉ cho 1.080 đoạn val (`Report/CHANGELOG_BAO_CAO.md`, mục 0a). `docs/report.md`: "Đoạn GT có vector teacher: 2990 / 2990". |
| 3 seed, Mục IV-G | không ghi trong báo cáo | best + `GraceFeel/htstep-omni-av-best-missing` | `Report/htstep_report_2311.pdf`, mục 2: train có teacher 6.754 = 5.431 + 1.323; OmniR@1 tính trên 2.990 teacher val. |
| (a) của Mục V | Fushion `uemr_chot` | best | `Fushion/docs/uemr_chot/UEMR_CHOT_01_UNIAV_BEST.md`, UniAV sha `9447de87…` |
| **9 lượt Bảng V và Bảng VI** | UEMR `f230bcf`, `tools/fetch_htstep.py` công khai | **`nguyenminh04/htstep-omni-av` `feats/` + `htstep-val-seen-feats` `omni_av/` = step 1014** (sha `b364ad23`, = `nguyenminh04/omni-adapters/checkpoint`) | `colab_gop_y/result.md` ô 9: "train có đặc trưng + teacher 5.465" (đúng số file của bộ cũ). Bộ val cũ có 179 video. Người dùng kiểm sha trên Colab ngày 03/12. |

Giới hạn: không log nào in tên repo HF của bộ teacher train. Ở `e790d42`, `tools/fetch_htstep.py` vẫn trỏ tới bộ cũ, nên bạn cùng nhóm đã thay thư mục `datasets/omni_av_feats` bằng tay (`.gitignore` có dòng `htstep-omni-av-best`). Bằng chứng duy nhất là số file và mẫu số của OmniR@1.

**Kết luận:** (f), (a)–(g), 3 seed và (a) của Mục V dùng bộ best. Chỉ các lượt Bảng V và Bảng VI dùng step 1014. Theo brief, việc này phải báo trước bước 2 (đã báo ngày 03/12). Ngày 03/12 người dùng quyết định không chạy lại (xem 0a).

0b.2 (so cosine trên 50 đoạn): **chờ**. Notebook `colab_gop_y/r2_step1_recipe.ipynb` sẽ ghi các số này vào `summary.json` → `teacher_check`:
- số video và số đoạn val của bộ best: kỳ vọng 510 / 2.990;
- cosine giữa vector best và vector cũ trên 50 đoạn val (min, trung bình);
- sanity gate OmniCosC 73,86 / OmniR@1 69,90 của (f) chấm bằng bộ best.

Không lấy lại được tệp teacher mà script chấm của bạn cùng nhóm đã đọc ngày 15/11 (máy của bạn ấy). Vì vậy bằng chứng là chấm lại ra đúng số của bài bằng bộ best.

## Bước 1 — (f) với recipe dự đoán

Notebook `colab_gop_y/r2_step1_recipe.ipynb` (dựng từ `r2_step1_cells.txt`). Mã: UEMR `e790d42`, đúng commit đã huấn luyện run14. Có cờ `SMOKE`. Kết quả lên HF `GraceFeel/uemr-gop-y`, thư mục `r2/step1/`. Trạng thái: **chờ chạy, cần đường dẫn checkpoint run14** (`F_CKPT`).

Lưu ý khi đọc số: mã chấm chính thức (`benchmark/eval_htstep.py`, `grounding_map`) giữ lại chỉ những dự đoán có bước thuộc recipe GT của video. Ở chế độ `pred`, một video bị đoán sai recipe sẽ bị bỏ toàn bộ dự đoán (bước của mỗi recipe là riêng), tức là mọi bước GT của video đó bị tính là bỏ sót. Đây là quy tắc của mã chính thức, không phải lựa chọn của nhóm.

Câu về mã chấm đã thêm vào Mục IV-I của `.tex`, ngay sau số 20,14 của (a). Notebook in R@0,5 và mIoU cho cả ba chế độ `gt` / `soft` / `pred` (ô 7, bảng chính và bảng nhóm).

Số: chờ. Cần `F_CKPT` (đường dẫn checkpoint run14); người dùng chưa điền.

## Bước 2 — (f) trên chỉ mục của (a)

Chưa làm. Teacher đã có quyết định (0a); còn chờ sanity gate của bước 1.

## Bước 3 — Thời gian trích đặc trưng

Notebook `colab_gop_y/r2_step3_featcost.ipynb` (dựng từ `r2_step3_cells.txt`), có cờ `SMOKE`. Kết quả lên HF `GraceFeel/uemr-gop-y`, thư mục `r2/step3/`.

- **Script:** HanLi-Retriever `77fc4fa`, `tools/pipeline/extract_features.py --model k400_f16`, batch 32, decode-ahead 8, như lượt trích YouCook2 (`Fushion/notebooks/uemr/uemr_final_benchmark.ipynb` ô 5; `docs/uemr_chot/UEMR_CHOT_03_BENCHMARK.md:114, 162`). Notebook gọi thẳng các hàm của script, không chép lại. Đặc trưng trích lại được so với đặc trưng đã lưu của cùng video (số dòng, cosine theo dòng), để chứng minh dùng đúng pipeline.
- **Mẫu:**
  - 30 video val_seen trong 510 video, phân tầng theo tam phân vị độ dài, seed 0. Giới hạn: chỉ lấy từ các video có mp4 lẻ trong `nguyenminh04/htstep-val-seen-videos` (part1–3, khoảng 335 video); số video có sẵn ở mỗi tầng được in ra.
  - 10 video YouCook2 trong 1.500 video, seed 0, đọc mp4 từ Drive (chỉ đọc).
  - ID ghi trong `sample_ids.json`; notebook cũng ghi `val_seen_510_ids.txt`, dùng lại được cho bước 5.
- **Hai cách đo:**
  - (1) Từng phần một: giải mã khung hình, giải mã âm thanh, InternVideo2, BEATs, VRAM đỉnh.
  - (2) Chạy như script thật: 8 luồng giải mã song song với GPU; thời gian là khoảng giữa hai video xong liên tiếp.
- **Bộ mã hoá văn bản OmniRetriever-HT:** batch 1, `encode_texts` của Fushion `c7e020e`. Đo 200 câu val và 200 câu YouCook2. Adapter được kiểm sha256 `5e9899aa…`.

**Điều kiện của 0,24 s/đoạn (đã trả lời được từ mã, không cần GPU).**
- Số 0,245 s/clip (YouCook2) và 0,231–0,246 (val) là `sec_per_clip` của `Fushion/omni_retrieval/encode.py` (`encode_av`, dòng 317–345): trung vị khoảng thời gian giữa hai clip xong liên tiếp. Clip được đọc bằng `DataLoader(num_workers=4)` (`--num-workers 4` trong ô 8 của benchmark).
- Vậy số này **đã gồm giải mã** 8 khung hình và 8 giây âm thanh, nhưng theo kiểu pipeline: phần giải mã chạy song song trên 4 worker CPU, chỉ lộ ra khi CPU chậm hơn GPU. Model chạy batch 1, bfloat16.
- Cách đo (2) của trích đặc trưng dùng cùng định nghĩa, nên hai bên so được cùng điều kiện; không cần đo thêm phần giải mã của Omni.

**Số đo (lần SMOKE ngày 03/12, đưa vào bài vì người dùng có thể không kịp chạy bản đầy đủ).**
- Nguồn:
  - `colab_gop_y/r2_step3_featcost_smoke_true.ipynb`, ô 9;
  - HF `GraceFeel/uemr-gop-y/smoke/r2/step3/` (`featcost.json`, `omni_text.json`, `info.json`, `sample_ids.json`).
- Máy và mã: A100-SXM4-40GB. HanLi `77fc4fa`; `extract_features.py` commit `b878676`. Checkpoint sha `46f7f3e1…` (InternVideo2 K400) và `5cc8b046…` (audio_6b). Adapter `5e9899aa…`.
- Mẫu: 5 video val (`Whkz9PYZo84`, `p_n1fYCyhjI`, `LKd9FMwEVrQ`, `Nx9fDPugEOg`, `CoNemJqqKbs`; tầng 2/2/1) và 4 video YouCook2 (`G5dAW-jtLhg`, `UmJk0WSl9Uc`, `c87PnAWDbOA`, `qkluMpILLdQ`); 1 lượt khởi động.
- Kết quả, s/phút video, trung vị [IQR]:

  | Phần | val | YouCook2 |
  |---|---|---|
  | Chạy như script | 7,774 [7,770; 7,778] | 7,763 [7,762; 7,765] |
  | Đo riêng: InternVideo2 | 7,593 | 7,581 |
  | Đo riêng: BEATs | 0,200 | 0,198 |
  | Đo riêng: giải mã khung hình | 0,739 | 0,408 |
  | Đo riêng: giải mã âm thanh | 0,188 | 0,193 |
  | Tổng tuần tự | 8,732 | 8,378 |

  VRAM: trọng số 2.309 MB, đỉnh 6.612 MB.
- Đối chiếu với đặc trưng đã lưu: số dòng khớp ở cả 9 video. a768 có cosine 1,0 ở mọi video. k768 có cosine 1,0 trên YouCook2; trên val, nhỏ nhất 0,893 (video `p_n1fYCyhjI`, trung bình 0,986). Trong bài không nêu số cosine.
- Bộ mã hoá văn bản OmniRetriever-HT, batch 1, bfloat16:
  - val (10 câu): 51,67 ms [51,58; 124,46];
  - YouCook2 (10 câu): 51,31 ms [50,59; 51,95];
  - VRAM trọng số 18.790 MB.
- Độ dài trung bình theo annotation: val 510 video 6,525 phút (391,5 s; kiểm lại trên máy bằng `docs/val_seen_510_ids.txt` + `annotations_val_seen.json`: 391,5 s); YouCook2 1.500 video 5,26 phút (315,6 s).
- Chi phí mỗi video, tính tay từ các số trên:

  | | val | YouCook2 |
  |---|---|---|
  | Trích đặc trưng | 7,774 × 6,525 = 50,73 s | 7,763 × 5,26 = 40,83 s |
  | Student (+ bộ định vị 0,091 s) | 50,8 s | 40,9 s |
  | Omni = Omni + student (+ Omni trên mọi đoạn) | + 8,0 s → 58,8 s | + 28,15 × 0,245 = 6,9 s → 47,8 s |
  | Tỉ lệ Omni / Student | 1,16 | 1,17 |

  Omni trên Đều theo độ dài (L cố định) không cần đặc trưng: khoảng 8,0 s/video.

Cách tính chi phí mỗi video, như đã định trước khi có số:
- Trích đặc trưng = s/phút video của cách đo (2) × độ dài trung bình. Notebook in độ dài trung bình của val 510 video và YouCook2 1.500 video, theo annotation.
- Bộ định vị = 0,091 s, lấy từ Bảng XIII.
- Omni trên mọi đoạn = 0,24 s × số đoạn mỗi video. Val: 8,0 s/video (Mục V-H). YouCook2: 28,15 đoạn × 0,245 s.

**Số đo lượt đầy đủ (SMOKE = False), dùng trong bài từ commit `6dadc78`.**
- Nguồn: `colab_gop_y/r2_step3_featcost_smoke_false.ipynb`, ô 6, 7 và 9; HF `GraceFeel/uemr-gop-y/r2/step3/`.
- Máy và mã như lần SMOKE (A100-SXM4-40GB, HanLi `77fc4fa`, `extract_features.py` `b878676`).
- Mẫu: 35 video val, 14 video YouCook2, 3 lượt khởi động. Thư mục `videos/` chưa được xoá giữa lần SMOKE và lượt này (bản notebook người dùng chạy chưa có dòng `rmtree` ở ô 3), nên mẫu có thể gồm cả video của lần SMOKE. Bài ghi đúng mẫu thực tế: 49 video.
- Kết quả, s/phút video, trung vị [IQR]:

  | Phần | val (35) | YouCook2 (14) |
  |---|---|---|
  | Chạy như script | 7,791 [7,778; 7,813] | 7,773 [7,753; 7,790] |
  | Đo riêng: InternVideo2 | 7,575 | 7,568 |
  | Đo riêng: BEATs | 0,197 | 0,197 |
  | Đo riêng: giải mã khung hình | 0,657 | 0,456 |
  | Đo riêng: giải mã âm thanh | 0,188 | 0,197 |
  | Tổng tuần tự | 8,622 | 8,407 |

  VRAM: trọng số 2.308,8 MB, đỉnh 6.612 MB. Đối chiếu đặc trưng đã lưu: số dòng khớp, không thiếu; cos_min val k768 0,831, a768 0,976; YouCook2 1,0 / 1,0. Trong bài không nêu số cosine.
- Bộ mã hoá văn bản OmniRetriever-HT, batch 1, bfloat16: val 200 câu 49,17 ms [48,78; 49,66]; YouCook2 200 câu 48,95 ms [48,51; 49,28]; VRAM trọng số 18.789,8 MB, đỉnh 18.819,6 MB.
- Chi phí mỗi video, tính như đã định:

  | | val | YouCook2 |
  |---|---|---|
  | Trích đặc trưng | 7,791 × 6,525 = 50,84 s | 7,773 × 5,26 = 40,89 s |
  | Student (+ bộ định vị 0,091 s) | 50,9 s | 41,0 s |
  | Omni = Omni + student (+ Omni trên mọi đoạn) | + 8,0 s → 58,9 s | + 6,9 s → 47,9 s |
  | Tỉ lệ Omni / Student | 1,16 | 1,17 |

## Bước 4 — Seed

4a, phần đã trả lời được không cần GPU: lượt (f) của Bảng V **không** phải một trong 3 seed của IV-G. Hai bên khác nhau ở:
- teacher: step 1014, 5.465 video train, so với best, 6.754 video train;
- tập chấm: 512 so với 510 video;
- OmniCosC / OmniR@1: Bảng V tính trên 179 video có teacher cũ, IV-G tính trên 2.990 đoạn.

Vì vậy chênh lệch 30,86 / 75,59 / 71,76 so với 31,30 / 74,08 / 70,30 không đọc thành nhiễu seed được.

4b: người dùng chưa chọn "chạy" hay "tạm bỏ" (ô trong tin nhắn ngày 03/12 còn để trống). Chưa viết notebook.

Cách viết thống kê: đã sửa trong `.tex`, vì brief yêu cầu sửa trong cả hai trường hợp.
- IV-G: "chênh lệch dưới khoảng 0,5 điểm" thành "hiệu hai lượt một seed có độ lệch chuẩn khoảng √2 × 0,30 ≈ 0,42; chênh lệch dưới khoảng 0,85 điểm chưa đủ để kết luận".
- IV-H: bỏ "0,6 điểm (hai độ lệch chuẩn)", trỏ về ngưỡng 0,85.
- IV-H, ý "Các nhiệm vụ phụ": bỏ "khoảng năm lần độ lệch chuẩn theo seed", thay bằng "vượt ngưỡng khoảng 0,85 điểm cho hai lượt một seed, nhưng mỗi bên chỉ có một seed".
- Sửa thêm một lỗi cũ ở IV-G: bài viết "30,99 nằm trong khoảng một độ lệch chuẩn của 31,30 ± 0,30", nhưng thật ra 31,30 − 30,99 = 0,31 > 0,30. Câu mới: "thấp hơn trung bình này 0,31 điểm, khoảng một độ lệch chuẩn".
- Chưa đụng tới các câu ở Hạn chế, Kết luận và tóm tắt: chúng chỉ nêu số, không nêu ngưỡng. Brief yêu cầu viết lại các câu này theo trung bình nhiều seed, nên việc này phụ thuộc 4b.

## Bản nộp (03/12, commit `4f1ddfa` trên `uemr-paper`)

Người dùng có thể không kịp chạy thêm, nên bản này chỉ dùng số đã có:
- Bảng XIII và Mục V-H dùng số của lần SMOKE bước 3; ghi rõ "đo trên 9 video, 20 câu".
- Hai ô (f)/recipe dự đoán của Bảng VIII ghi "--*", kèm chú thích "chưa chạy".
- Tỉ lệ 88 lần giới hạn trong trường hợp "đặc trưng có sẵn"; thêm tỉ lệ toàn hệ thống 1,16 (V-H, Hạn chế, Kết luận).
- Bảng I: thêm độ dài trung bình 392 s (val 510) và 316 s (YouCook2 1.500).
- `docs/val_seen_510_ids.txt`: lấy từ danh sách `val/` của `GraceFeel/htstep-omni-av-best`, công khai, 510 ID, đều có trong `annotations_val_seen.json`.
- Thư `THU_TRA_LOI_PHAN_BIEN.md`: mọi ô đã điền bằng số thật hoặc chuyển sang mục "Những điểm chưa thực hiện được". Chỉ còn ô ⟦mã bài⟧.

Tiêu chí của brief chưa đạt:
- Mục V chưa có số của (f) (cần run14);
- Bảng VIII còn hai ô "--*";
- kết luận đơn nhiệm / đa nhiệm vẫn dựa trên một seed;
- Bảng III chưa có @0,3/0,5/0,7 cho hai dòng chạy lại;
- Bảng V chưa có số ridge dùng riêng;
- `val_seen_512_ids.txt` chưa có: file đang nằm trên HF riêng tư `GraceFeel/uemr-gop-y`, tên `val_seen_510_ids.txt`, chứa 512 ID.

## Ô trong thư còn trống

Chỉ còn ⟦mã bài⟧.
