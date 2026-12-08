"""Confere as dependências axiomáticas impressas pelo Lean."""
import re
import sys
from pathlib import Path

TEOREMAS = {
    "literal_contradiction", "all_lose_iff", "no_winner_iff",
    "bounded_loss", "negative_sum_counterexample",
    "best_response_inequalities", "risk_dominance_threshold",
}
PERMITIDOS = {"propext", "Classical.choice", "Quot.sound"}


def main():
    log = Path(sys.argv[1]).read_text(encoding="utf-8")
    encontrados = set()
    for nome, axiomas in re.findall(
            r"'DilmaRousseff\.(\w+)' (?:depends on axioms: "
            r"\[([^\]]*)\]|does not depend on any axioms)", log):
        encontrados.add(nome)
        usados = {a.strip() for a in axiomas.split(",") if a.strip()}
        if usados - PERMITIDOS:
            raise SystemExit(f"{nome}: axiomas não permitidos: {usados - PERMITIDOS}")
        print(f"{nome}: OK ({', '.join(sorted(usados)) or 'nenhum axioma'})")
    if encontrados != TEOREMAS:
        raise SystemExit(f"Auditoria incompleta: {TEOREMAS - encontrados}")
    print("TOTAL: 7/7 declarações auditadas.")


if __name__ == "__main__":
    main()
