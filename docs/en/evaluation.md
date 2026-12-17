# Held-Out Evaluation & Error Analysis

## 1. Held-Out Test Summary (`n = 1,298`)
- **Macro-F1:** **`0.6184`** (*95% Bootstrap CI:* `0.5771 – 0.6590`)
- **Top-3 Accuracy:** **`0.9561`** (`95.61%`)
- **Balanced Accuracy:** **`0.6505`**

## 2. Per-Class Performance
- **Strongest Topics:** `cs.RO` (`F1 = 0.8969`, support `95`), `cs.CV` (`0.8532`, support `250`), `cs.NE` (`0.8267`, support `77`), `cs.IR` (`0.7846`, support `68`).
- **Mid-Range Topics:** `cs.CL` (`0.7051`), `stat.ML` (`0.6846`), `cs.LG` (`0.6026`), `cs.CR` (`0.5714`).
- **Weakest Topics:** `cs.AI` (`0.4423`), `cs.HC` (`0.4000`, support `9`), `cs.SE` (`0.3529`, support `14`), `stat.ME` (`0.3000`, support `12`).

## 3. Error Analysis & Interpretation
Most confusions occur between naturally overlapping disciplines (`cs.LG` <-> `stat.ML` <-> `cs.AI`) because arXiv papers are inherently multi-label. Achieving **`95.61%` Top-3 Accuracy** confirms high practical utility for assisted topic tagging. The top 25 highest-confidence test errors are logged in `reports/test_errors_top.csv`.
