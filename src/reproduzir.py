"""Reexecuta a versão 2 e exporta seu log e a tabela CSV."""
import argparse
import csv
import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--saida", type=Path, default=ROOT / "results")
    args = parser.parse_args()
    run = subprocess.run(
        [sys.executable, str(ROOT / "src" / "verificacao_dilma_v2.py")],
        check=True, capture_output=True, encoding="utf-8",
    )
    lines = run.stdout.splitlines()
    rows = [line.split(" | ") for line in lines
            if re.match(r"^\d{2} \| ", line)]
    if (len(rows) != 15 or [r[0] for r in rows] !=
            [f"{i:02}" for i in range(1, 16)] or
            any(len(r) != 4 or r[3] != "OK" for r in rows)):
        raise RuntimeError("Relatório de verificação incompleto.")
    args.saida.mkdir(parents=True, exist_ok=True)
    (args.saida / "verificacao_dilma_v2.log").write_text(
        run.stdout, encoding="utf-8", newline="\n")
    with (args.saida / "consultas_lra.csv").open(
            "w", encoding="utf-8", newline="") as f:
        writer = csv.writer(f, lineterminator="\n")
        writer.writerow(["id", "consulta", "resultado", "situacao"])
        writer.writerows(rows)
    print(run.stdout, end="")


if __name__ == "__main__":
    main()
