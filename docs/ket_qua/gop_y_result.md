# ô 7

$ /usr/bin/python3 -u gopy_cost.py ckpt/full/model_best.pth.tar /content/logs/cost.json {}
{
"gpu": "NVIDIA A100-SXM4-40GB",
"cpu_threads": 6,
"params_M": 136.52,
"GFLOPs_per_video": 41.55,
"vram_weights_MB": 544.4,
"gpu_batch1": {
"videos": 100,
"median_s": 0.091,
"mean_s": 0.0908
},
"vram_peak_batch1_MB": 584.2,
"gpu_val_batch32": {
"videos": 512,
"total_s": 14.29
},
"vram_peak_batch32_MB": 1208.2,
"cpu_batch1": {
"videos": 20,
"median_s": 0.2299,
"mean_s": 0.2293
},
"maxsim_gpu": {
"vectors": 42225,
"dim": 3584,
"dtype": "float16",
"index_MB": 288.6,
"ms_per_query_median": 0.484
},
"maxsim_cpu": {
"vectors": 42225,
"dim": 3584,
"dtype": "float32",
"index_MB": 577.3,
"ms_per_query_median": 9.576
}
}

# ô 9

train có nhãn {'videos': 17472, 'segments': 103293, 'steps_per_video': 5.91, 'dur_mean_s': 393.9, 'dur_median_s': 342.0, 'hours': 1911.7, 'seg_mean_s': 14.88, 'seg_median_s': 7.47}
train có đặc trưng {'videos': 7149, 'segments': 43144, 'steps_per_video': 6.03, 'dur_mean_s': 399.5, 'dur_median_s': 348.0, 'hours': 793.3, 'seg_mean_s': 15.31, 'seg_median_s': 7.78}
train có đặc trưng + teacher {'videos': 5465, 'segments': 33705, 'steps_per_video': 6.17, 'dur_mean_s': 400.0, 'dur_median_s': 350.0, 'hours': 607.2, 'seg_mean_s': 15.45, 'seg_median_s': 7.92}
val_seen {'videos': 600, 'segments': 3441, 'steps_per_video': 5.74, 'dur_mean_s': 382.8, 'dur_median_s': 331.0, 'hours': 63.8, 'seg_mean_s': 15.9, 'seg_median_s': 7.69}
val_seen có đặc trưng {'videos': 512, 'segments': 3003, 'steps_per_video': 5.87, 'dur_mean_s': 391.0, 'dur_median_s': 350.5, 'hours': 55.6, 'seg_mean_s': 16.08, 'seg_median_s': 7.65}

# ô 10

| run            | patch / --set                       | epoch | mAP GT | mAP đoán | Acc GT | Acc đoán | ArtAcc | OmniCosC | OmniR@1 | ΔmAP GT vs full |
| -------------- | ----------------------------------- | ----- | ------ | -------- | ------ | -------- | ------ | -------- | ------- | --------------- |
| full           | -                                   | 9     | 30.86  | 30.22    | 66.90  | 65.29    | 62.30  | 75.59    | 71.76   | +0.00           |
| aft_like       | zero_audio 0 0 use_omni_nce=False 0 | 11    | 32.04  | 31.11    | 69.27  | 67.82    | 0.00   | 51.24    | 32.87   | +1.17           |
| no_audio       | zero_audio                          | 11    | 30.82  | 30.28    | 69.13  | 68.17    | 63.87  | 75.28    | 68.70   | -0.04           |
| no_video       | zero_video                          | 11    | 17.74  | 16.84    | 41.48  | 40.11    | 6.64   | 57.77    | 31.76   | -13.12          |
| no_xatt        | no_xatt                             | 9     | 30.93  | 30.20    | 67.18  | 65.50    | 62.11  | 75.62    | 71.67   | +0.07           |
| no_rcond       | no_rcond                            | 9     | 27.04  | 21.49    | 62.18  | 48.02    | 62.70  | 75.05    | 71.11   | -3.82           |
| no_distill     | 0 0 use_omni_nce=False              | 11    | 30.42  | 30.03    | 63.86  | 63.29    | 61.52  | 53.71    | 37.69   | -0.44           |
| no_recipe_head | 0                                   | 9     | 31.52  | 30.91    | 69.73  | 67.85    | 0.00   | 75.81    | 73.24   | +0.65           |
| loc_only       | 0 0 use_omni_nce=False 0            | 9     | 32.42  | 31.75    | 66.20  | 65.16    | 0.20   | 50.67    | 39.44   | +1.56           |

| run            | nhóm video  | số video | mAP GT | mAP đoán | Acc GT | Acc đoán |
| -------------- | ----------- | -------- | ------ | -------- | ------ | -------- |
| full           | all         | 512      | 30.86  | 30.22    | 66.90  | 65.29    |
| full           | recipe_dung | 319      | 34.73  | 34.73    | 65.18  | 65.18    |
| full           | recipe_sai  | 193      | 32.84  | 30.56    | 71.69  | 65.61    |
| aft_like       | all         | 512      | 32.04  | 31.11    | 69.27  | 67.82    |
| no_audio       | all         | 512      | 30.82  | 30.28    | 69.13  | 68.17    |
| no_video       | all         | 512      | 17.74  | 16.84    | 41.48  | 40.11    |
| no_xatt        | all         | 512      | 30.93  | 30.20    | 67.18  | 65.50    |
| no_rcond       | all         | 512      | 27.04  | 21.49    | 62.18  | 48.02    |
| no_distill     | all         | 512      | 30.42  | 30.03    | 63.86  | 63.29    |
| no_recipe_head | all         | 512      | 31.52  | 30.91    | 69.73  | 67.85    |
| loc_only       | all         | 512      | 32.42  | 31.75    | 66.20  | 65.16    |

cost.json

```
{
 "gpu": "NVIDIA A100-SXM4-40GB",
 "cpu_threads": 6,
 "params_M": 136.52,
 "GFLOPs_per_video": 41.55,
 "vram_weights_MB": 544.4,
 "gpu_batch1": {
  "videos": 100,
  "median_s": 0.091,
  "mean_s": 0.0908
 },
 "vram_peak_batch1_MB": 584.2,
 "gpu_val_batch32": {
  "videos": 512,
  "total_s": 14.29
 },
 "vram_peak_batch32_MB": 1208.2,
 "cpu_batch1": {
  "videos": 20,
  "median_s": 0.2299,
  "mean_s": 0.2293
 },
 "maxsim_gpu": {
  "vectors": 42225,
  "dim": 3584,
  "dtype": "float16",
  "index_MB": 288.6,
  "ms_per_query_median": 0.484
 },
 "maxsim_cpu": {
  "vectors": 42225,
  "dim": 3584,
  "dtype": "float32",
  "index_MB": 577.3,
  "ms_per_query_median": 9.576
 }
}
```

data_stats.json

```
{
 "train có nhãn": {
  "videos": 17472,
  "segments": 103293,
  "steps_per_video": 5.91,
  "dur_mean_s": 393.9,
  "dur_median_s": 342.0,
  "hours": 1911.7,
  "seg_mean_s": 14.88,
  "seg_median_s": 7.47
 },
 "train có đặc trưng": {
  "videos": 7149,
  "segments": 43144,
  "steps_per_video": 6.03,
  "dur_mean_s": 399.5,
  "dur_median_s": 348.0,
  "hours": 793.3,
  "seg_mean_s": 15.31,
  "seg_median_s": 7.78
 },
 "train có đặc trưng + teacher": {
  "videos": 5465,
  "segments": 33705,
  "steps_per_video": 6.17,
  "dur_mean_s": 400.0,
  "dur_median_s": 350.0,
  "hours": 607.2,
  "seg_mean_s": 15.45,
  "seg_median_s": 7.92
 },
 "val_seen": {
  "videos": 600,
  "segments": 3441,
  "steps_per_video": 5.74,
  "dur_mean_s": 382.8,
  "dur_median_s": 331.0,
  "hours": 63.8,
  "seg_mean_s": 15.9,
  "seg_median_s": 7.69
 },
 "val_seen có đặc trưng": {
  "videos": 512,
  "segments": 3003,
  "steps_per_video": 5.87,
  "dur_mean_s": 391.0,
  "dur_median_s": 350.5,
  "hours": 55.6,
  "seg_mean_s": 16.08,
  "seg_median_s": 7.65
 }
}
```

512 ID -> val_seen_510_ids.txt
XONG
