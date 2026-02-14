# -*- coding: utf-8 -*-
"""Validador de Email e CPF."""

import re
from typing import Tuple


def calc_dv_cpf(digs: str) -> int:
    pesos = list(range(10, 1, -1))
    s = sum(int(d) * p for d, p in zip(digs, pesos))
    r = s % 11
    return 0 if r < 2 else 11 - r


def validar_cpf(cpf: str) -> Tuple[bool, str]:
    """Retorna (válido, motivo)."""
    cpf = re.sub(r"\D", "", cpf)
    if len(cpf) != 11:
        return False, "CPF deve ter 11 dígitos"
    if cpf == cpf[0] * 11:
        return False, "CPF repetido inválido"
    dv1 = calc_dv_cpf(cpf[:9])
    if int(cpf[9]) != dv1:
        return False, "Dígito verificador 1 inválido"
    dv2 = calc_dv_cpf(cpf[:10])
    if int(cpf[10]) != dv2:
        return False, "Dígito verificador 2 inválido"
    return True, "OK"


def validar_email_formato(email: str) -> bool:
    return bool(re.match(r"^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$", email))


def validar_email(email: str) -> Tuple[bool, str]:
    """Validação básica. MX/SMTP opcional com dnspython."""
    email = email.strip().lower()
    if not email:
        return False, "Vazio"
    if not validar_email_formato(email):
        return False, "Formato inválido"
    if len(email) > 254:
        return False, "Muito longo"
    return True, "OK"
