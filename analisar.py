"""Triagem local de registros fictícios de autenticação. Python 3.10+."""

import csv
from collections import defaultdict, deque
from datetime import datetime, timedelta
from ipaddress import ip_address
from pathlib import Path

JANELA = timedelta(minutes=5)
MINIMO = 2
ARQUIVO = Path(__file__).with_name("eventos.csv")


def ler_eventos(arquivo):
    """Lê horários em UTC e ordena os eventos, mantendo empates na ordem do CSV."""
    registros = []
    with open(arquivo, encoding="utf-8-sig", newline="") as entrada:
        linhas = csv.reader(entrada)
        if next(linhas, None) != ["horario_utc", "conta", "ip", "evento"]:
            raise ValueError("Cabeçalho diferente do esperado em eventos.csv")
        for linha in linhas:
            try:
                horario, conta, ip, evento = (campo.strip() for campo in linha)
                instante = datetime.strptime(horario, "%Y-%m-%dT%H:%M:%S")
                origem = str(ip_address(ip))
                if not conta or evento not in {"login_failed", "login_success", "logout"}:
                    raise ValueError("Conta vazia ou evento desconhecido")
            except ValueError as erro:
                raise ValueError(f"Linha {linhas.line_num} inválida: {erro}") from erro
            registros.append((instante, conta, origem, evento))
    return sorted(registros, key=lambda registro: registro[0])


def detectar(registros):
    """Recebe eventos em ordem cronológica e separa falhas por conta e IP."""
    falhas = defaultdict(deque)
    alertas = []
    for instante, conta, ip, evento in registros:
        chave = (conta, ip)
        fila = falhas[chave]
        # Uma falha de exatamente cinco minutos atrás ainda conta.
        while fila and instante - fila[0] > JANELA:
            fila.popleft()
        if evento == "login_failed":
            fila.append(instante)
        elif evento == "login_success":
            if len(fila) >= MINIMO:
                alertas.append((conta, ip, tuple(fila), instante))
            # Cada sucesso encerra a sequência daquela conta e daquele IP.
            falhas.pop(chave)
        # Um logout não altera o histórico de tentativas de login.
    return alertas


def resumo(registros):
    alertas = detectar(registros)
    linhas = [f"Eventos: {len(registros)} | Alertas: {len(alertas)}"]
    for conta, ip, falhas, sucesso in alertas:
        horarios = ", ".join(t.strftime("%Y-%m-%d %H:%M:%S") for t in falhas)
        linhas.extend([
            f"Conta: {conta} | IP: {ip}",
            f"Falhas (UTC): {horarios}",
            f"Sucesso (UTC): {sucesso:%Y-%m-%d %H:%M:%S}",
        ])
    return "\n".join(linhas)


if __name__ == "__main__":
    try:
        print(resumo(ler_eventos(ARQUIVO)))
    except (OSError, ValueError, csv.Error) as erro:
        raise SystemExit(f"Erro ao ler os eventos: {erro}") from erro
