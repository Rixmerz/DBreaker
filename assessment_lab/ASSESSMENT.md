# Forensic assessment

9 routines assessed from a restored dump with no production traffic (46s). Estimated effort: **~110 hours** including certification. This is a sizing aid, not a certificate: only observed behavior can be certified.

| routine | tier | wrapped | paths found | saturated | tables (written) | flags | est. hours |
| --- | --- | --- | --- | --- | --- | --- | --- |
| `pr_transferir` | amber | yes | 6 | yes | 6 (3) | triggers | 19.0 |
| `pkg_caja.retirar` | amber | yes | 5 | yes | 2 (2) | package state? | 16.5 |
| `pr_calcular_interes` | amber | yes | 4 | no | 3 (2) | — | 15.5 |
| `pr_reversar_transferencia` | amber | yes | 3 | yes | 4 (1) | commit inside; triggers | 14.5 |
| `pkg_caja.retiros_sesion` | amber | yes | 1 | yes | 2 (0) | package state? | 8.5 |
| `pr_aplicar_pago` | green | yes | 4 | yes | 2 (2) | — | 11.0 |
| `pr_evaluar_mora` | green | yes | 3 | yes | 3 (3) | — | 11.0 |
| `pr_auditar_transferencia` | green | yes | 3 | yes | 1 (1) | — | 8.0 |
| `fn_categoria_riesgo` | green | yes | 2 | yes | 2 (0) | — | 6.0 |

## Details

### `fn_categoria_riesgo` — green
- signature: `FUNCTION fn_categoria_riesgo(p_cliente_id IN NUMBER) RETURN VARCHAR2`
- dependencies: tables clientes, cuentas; sequences —; triggers —
- synthetic probes: 39 valid, 1 discarded; paths found over time: [1, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2]
- outcomes: OK×39
- tables written: —

### `pr_aplicar_pago` — green
- signature: `PROCEDURE pr_aplicar_pago(p_cuenta_id IN NUMBER, p_monto IN NUMBER, p_saldo_final OUT NUMBER)`
- dependencies: tables cuentas, movimientos; sequences seq_movimientos; triggers —
- synthetic probes: 36 valid, 4 discarded; paths found over time: [1, 1, 2, 2, 4, 4, 4, 4, 4, 4, 4, 4]
- outcomes: -20001×22, -20002×3, -20003×1, OK×10
- tables written: cuentas, movimientos

### `pr_auditar_transferencia` — green
- signature: `PROCEDURE pr_auditar_transferencia(p_id IN NUMBER, p_origen IN NUMBER, p_monto IN NUMBER, p_comision IN NUMBER)`
- dependencies: tables auditoria; sequences seq_auditoria; triggers —
- synthetic probes: 40 valid, 0 discarded; paths found over time: [1, 2, 2, 2, 2, 3, 3, 3, 3, 3]
- outcomes: -1400×2, OK×38
- tables written: auditoria

### `pr_calcular_interes` — amber
- signature: `PROCEDURE pr_calcular_interes(p_cuenta_id IN NUMBER, p_interes OUT NUMBER)`
- dependencies: tables cuentas, movimientos, tbl_tasas; sequences seq_movimientos; triggers —
- synthetic probes: 39 valid, 1 discarded; paths found over time: [1, 1, 2, 2, 2, 3, 3, 3, 3, 3, 3, 4, 4]
- outcomes: -1403×27, -20010×1, OK×11
- tables written: cuentas, movimientos
- path discovery did not saturate: more probing/traffic needed

### `pr_evaluar_mora` — green
- signature: `PROCEDURE pr_evaluar_mora(p_marcadas OUT NUMBER)`
- dependencies: tables alertas, cuentas, movimientos; sequences seq_alertas, seq_movimientos; triggers —
- synthetic probes: 36 valid, 4 discarded; paths found over time: [1, 1, 2, 2, 2, 2, 2, 2, 2, 3, 3, 3]
- outcomes: OK×36
- tables written: alertas, cuentas, movimientos

### `pr_reversar_transferencia` — amber
- signature: `PROCEDURE pr_reversar_transferencia(p_id IN NUMBER, p_motivo IN VARCHAR2)`
- dependencies: tables auditoria, bitacora_intentos, cuentas, transferencias; sequences seq_auditoria, seq_bitacora; triggers trg_transferencias_aud
- synthetic probes: 40 valid, 0 discarded; paths found over time: [1, 2, 3, 3, 3, 3, 3, 3, 3, 3]
- outcomes: -20040×36, -20041×1, -20042×3
- tables written: bitacora_intentos
- commits inside the call (autonomous transaction or explicit COMMIT)
- trigger cascade on dependent tables

### `pr_transferir` — amber
- signature: `PROCEDURE pr_transferir(p_origen IN NUMBER, p_destino IN NUMBER, p_monto IN NUMBER, p_id OUT NUMBER, p_fecha_valor OUT DATE)`
- dependencies: tables auditoria, clientes, cuentas, feriados, tbl_comisiones, transferencias; sequences seq_auditoria, seq_transfer; triggers trg_transferencias_aud
- synthetic probes: 39 valid, 1 discarded; paths found over time: [1, 2, 4, 4, 4, 4, 4, 4, 5, 6, 6, 6, 6]
- outcomes: -1403×28, -20031×2, -20033×4, -20034×2, OK×3
- tables written: auditoria, cuentas, transferencias
- trigger cascade on dependent tables

### `pkg_caja.retirar` — amber
- signature: `PROCEDURE pkg_caja.retirar(p_cuenta_id IN NUMBER, p_monto IN NUMBER, p_saldo OUT NUMBER)`
- dependencies: tables cuentas, retiros; sequences seq_retiros; triggers —
- synthetic probes: 37 valid, 3 discarded; paths found over time: [1, 5, 5, 5, 5, 5, 5, 5, 5, 5, 5, 5, 5]
- outcomes: -1403×64, -20050×25, -20051×4, -20052×10, OK×26
- tables written: cuentas, retiros
- packaged: may keep session (package) state; probe as sessions

### `pkg_caja.retiros_sesion` — amber
- signature: `FUNCTION pkg_caja.retiros_sesion() RETURN NUMBER`
- dependencies: tables cuentas, retiros; sequences seq_retiros; triggers —
- synthetic probes: 37 valid, 3 discarded; paths found over time: [1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1]
- outcomes: OK×130
- tables written: —
- packaged: may keep session (package) state; probe as sessions
