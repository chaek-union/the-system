"""라이브러리를 제외하고 마우스 개체와 한배새끼 쌍으로 묶는다. 02, 03과 fig1이 함께 쓴다."""
import csv
from collections import defaultdict


def read_tsv(path):
    with open(path, encoding="utf-8", newline="") as handle:
        return list(csv.DictReader(handle, delimiter="\t"))


def write_tsv(path, rows):
    with open(path, "w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, rows[0].keys(), delimiter="\t", lineterminator="\n")
        writer.writeheader()
        writer.writerows(rows)


def litter_pairs(scores, min_reads):
    """한배새끼 쌍마다 LPS 값에서 식염수 값을 뺀다. 남은 수도 함께 돌려준다."""
    kept = [row for row in scores if int(row["reads"]) >= min_reads]
    mice = defaultdict(list)
    for row in kept:
        mice[(row["litter"], row["treatment"])].append(row)
    mean = {
        key: (
            sum(float(row["score"]) for row in rows) / len(rows),
            float(rows[0]["serum_il6_pg_ml"]),
        )
        for key, rows in mice.items()
    }
    pairs = []
    for litter in sorted({litter for litter, _ in mean}):
        if (litter, "lps") in mean and (litter, "saline") in mean:
            lps, saline = mean[(litter, "lps")], mean[(litter, "saline")]
            pairs.append(
                {
                    "litter": litter,
                    "saline": saline[0],
                    "lps": lps[0],
                    "diff": lps[0] - saline[0],
                    "il6_diff": lps[1] - saline[1],
                }
            )
    counts = {"n_libraries": len(kept), "n_mice": len(mice), "n_litters": len(pairs)}
    return pairs, counts
