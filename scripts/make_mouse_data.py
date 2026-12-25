#!/usr/bin/env python3
"""가상의 신경면역학 연구실이 쓰는 해마 microglia 표적 RNA-seq 자료를 지어낸다.

한배새끼 쌍 12개에서 성체 마우스 24마리(배마다 식염수 1마리, LPS 1마리)를 쓰고
마우스마다 해마 microglia RNA로 기술적 라이브러리 2개씩 모두 48개를 만든 것으로
꾸민다. 유전자 60개는 염증 반응 유전자 20개(IR01~IR20)와 항상성 기준 유전자
40개(HM01~HM40)로 구성한다. 실제 측정값이 아니다.
"""
import math
import pathlib
import random

OUT = pathlib.Path(__file__).resolve().parent.parent / (
    "examples/neuroimmune-lab/shared/projects/microglia-lps/input"
)
N_IR = 20
N_HM = 40
GENES = [f"IR{i:02d}" for i in range(1, N_IR + 1)] + [
    f"HM{i:02d}" for i in range(1, N_HM + 1)
]
LOW = {  # 서열이 적게 나온 라이브러리
    "B07-S-1": 6120,
    "B07-S-2": 7480,
    "B03-L-2": 8350,
    "B10-L-1": 14210,
    "B05-S-2": 17660,
}
rng = random.Random(20260907)


def draw(weights, reads):
    counts = [0] * len(GENES)
    for idx in rng.choices(range(len(GENES)), weights=weights, k=reads):
        counts[idx] += 1
    return counts


def main():
    libraries = ["library\tmouse\tlitter\ttreatment\tserum_il6_pg_ml"]
    columns = {}
    for number in range(1, 13):
        litter = f"B{number:02d}"
        base_ir = [rng.gauss(0.0, 0.35) for _ in range(N_IR)]
        base_hm = [rng.gauss(1.35, 0.35) for _ in range(N_HM)]
        saline_il6 = rng.uniform(5.0, 12.0)
        il6_gain = rng.uniform(18.0, 125.0)
        if litter == "B07":
            il6_gain = 132.4  # 높은 혈청 IL-6 차이를 가진 한배새끼 쌍
        for treatment, code, il6 in (
            ("saline", "S", saline_il6),
            ("lps", "L", saline_il6 + il6_gain),
        ):
            mouse = f"{litter}-{code}"
            ir_shift = 0.0
            hm_shift = 0.0
            if treatment == "lps":
                ir_shift = 0.30 + 0.0053 * il6_gain + rng.gauss(0.0, 0.34)
                hm_shift = -0.18 - 0.0015 * il6_gain + rng.gauss(0.0, 0.08)
            base_weights = [
                math.exp(v + ir_shift + rng.gauss(0.0, 0.12)) for v in base_ir
            ] + [math.exp(v + hm_shift + rng.gauss(0.0, 0.12)) for v in base_hm]
            for repeat in (1, 2):
                library = f"{mouse}-{repeat}"
                reads = LOW.get(library, rng.randint(24000, 52000))
                weights = base_weights[:]
                if library == "B07-S-2":  # 증폭이 치우친 저깊이 라이브러리
                    weights[N_IR] *= 65.0
                elif library == "B07-S-1":
                    weights[N_IR + 1] *= 6.0
                elif library == "B03-L-2":
                    weights[N_IR] *= 7.0
                columns[library] = draw(weights, reads)
                libraries.append(f"{library}\t{mouse}\t{litter}\t{treatment}\t{il6:.1f}")
    OUT.mkdir(parents=True, exist_ok=True)
    (OUT / "libraries.tsv").write_text("\n".join(libraries) + "\n", encoding="utf-8")
    rows = ["gene\t" + "\t".join(columns)]
    for idx, gene in enumerate(GENES):
        rows.append(f"{gene}\t" + "\t".join(str(c[idx]) for c in columns.values()))
    (OUT / "counts.tsv").write_text("\n".join(rows) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
