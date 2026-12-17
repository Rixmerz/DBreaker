"""Genera lab/oracle/02_seed.sql de forma determinista (semilla fija).

Uso: python lab/gen_seed.py > lab/oracle/02_seed.sql
"""
import random
from datetime import date, timedelta

rng = random.Random(20260105)
LAB_START = date(2026, 1, 5)

TASAS = [
    ("CONSUMO", 0, 1_000_000, "0.2450"),
    ("CONSUMO", 1_000_000, 5_000_000, "0.1875"),
    ("CONSUMO", 5_000_000, 50_000_000, "0.1520"),
    ("HIPOTEC", 0, 20_000_000, "0.0650"),
    ("HIPOTEC", 20_000_000, 200_000_000, "0.0590"),
    ("TARJETA", 0, 500_000, "0.3300"),
    ("TARJETA", 500_000, 3_000_000, "0.2975"),
    # TARJETA >= 3.000.000 queda sin tramo a propósito.
]

NOMBRES = [
    "Ana Rojas", "Bruno Diaz", "Carla Soto", "Diego Fuentes", "Elisa Mora",
    "Felipe Vera", "Gloria Pino", "Hector Lagos", "Ines Campos", "Jorge Rios",
    "Karen Silva", "Luis Pardo", "Marta Ulloa", "Nicolas Paz", "Olga Reyes",
    "Pablo Tapia", "Rosa Medina", "Sergio Leon", "Tania Vidal", "Victor Araya",
]


def money(lo, hi):
    return round(rng.uniform(lo, hi) / 1000) * 1000 + rng.choice([0, 0, 0, 350, 990])


def main():
    out = ["-- Generado por lab/gen_seed.py; no editar a mano.", ""]
    for tipo, lo, hi, tasa in TASAS:
        out.append(
            f"INSERT INTO tbl_tasas (tipo, monto_min, monto_max, tasa_anual) "
            f"VALUES ('{tipo}', {lo}, {hi}, {tasa});"
        )
    out.append("")
    for i, nombre in enumerate(NOMBRES, start=1):
        seg = "PYME" if i % 4 == 0 else "PERSONA"
        out.append(f"INSERT INTO clientes (id, nombre, segmento) VALUES ({i}, '{nombre}', '{seg}');")
    out.append("")
    cta_id = 100
    for cli in range(1, 21):
        n = 0 if cli in (7, 15) else rng.choice([1, 2, 2, 3, 3, 4, 5])
        for _ in range(n):
            cta_id += 1
            tipo = rng.choice(["CONSUMO", "CONSUMO", "TARJETA", "TARJETA", "HIPOTEC"])
            estado = rng.choices(["AL_DIA", "MOROSA", "BLOQUEADA"], [70, 20, 10])[0]
            if tipo == "CONSUMO":
                deuda = money(0, 8_000_000)
            elif tipo == "TARJETA":
                deuda = money(0, 3_600_000)
            else:
                deuda = money(5_000_000, 120_000_000)
            if rng.random() < 0.08:
                deuda = 0
            favor = 0 if rng.random() < 0.9 else money(1_000, 50_000)
            if rng.random() < 0.1:
                fup = "NULL"
            else:
                d = LAB_START - timedelta(days=rng.randint(0, 75))
                fup = f"DATE '{d.isoformat()}'"
            out.append(
                "INSERT INTO cuentas (id, cliente_id, tipo, estado, saldo_deuda, saldo_favor, "
                f"fecha_ultimo_pago) VALUES ({cta_id}, {cli}, '{tipo}', '{estado}', {deuda}, "
                f"{favor}, {fup});"
            )
    out.append("")
    out.append("COMMIT;")
    print("\n".join(out))


if __name__ == "__main__":
    main()
