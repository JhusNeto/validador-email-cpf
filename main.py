#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Validador de Emails e CPF.
input.csv → validador → lista_ok.csv + lista_erro.csv
"""

import csv
import sys
from pathlib import Path

from src.validators import validar_email, validar_cpf

COL_EMAIL = "email"
COL_CPF = "cpf"


def processar(input_path: Path, output_dir: Path):
    output_dir = Path(output_dir)
    output_dir.mkdir(exist_ok=True)
    ok_path = output_dir / "lista_ok.csv"
    erro_path = output_dir / "lista_erro.csv"

    with open(input_path, encoding="utf-8") as f:
        reader = csv.DictReader(f)
        rows_ok, rows_erro = [], []
        for row in reader:
            email = row.get(COL_EMAIL, row.get("Email", ""))
            cpf = row.get(COL_CPF, row.get("CPF", ""))
            val_email, msg_email = validar_email(email)
            val_cpf, msg_cpf = validar_cpf(cpf) if cpf else (True, "-")
            row["_erro"] = f"email:{msg_email}" if not val_email else (f"cpf:{msg_cpf}" if not val_cpf else "")
            if val_email and (not cpf or val_cpf):
                rows_ok.append({k: v for k, v in row.items() if not k.startswith("_")})
            else:
                row["_motivo"] = row["_erro"]
                rows_erro.append(row)

    if rows_ok:
        cols = list(rows_ok[0].keys())
        with open(ok_path, "w", newline="", encoding="utf-8") as f:
            w = csv.DictWriter(f, fieldnames=cols, extrasaction="ignore")
            w.writeheader()
            w.writerows(rows_ok)
    if rows_erro:
        cols = [c for c in rows_erro[0] if not c.startswith("_")] + ["motivo"]
        with open(erro_path, "w", newline="", encoding="utf-8") as f:
            w = csv.DictWriter(f, fieldnames=cols, extrasaction="ignore")
            w.writeheader()
            for r in rows_erro:
                r["motivo"] = r.get("_erro", "")
                w.writerow({k: r.get(k) for k in cols})

    return ok_path, erro_path


if __name__ == "__main__":
    inp = Path(sys.argv[1]) if len(sys.argv) > 1 else Path("input/amostra.csv")
    Path("input").mkdir(exist_ok=True)
    if not inp.exists():
        Path("input/amostra.csv").write_text("email,cpf\njoao@email.com,123.456.789-09\ninvalido@,111.111.111-11\n")
        inp = Path("input/amostra.csv")
    o, e = processar(inp, Path("output"))
    print(f"OK: {o}\nErro: {e}")
