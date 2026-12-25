# AGENTS.md — Lap Timer DIY (Board A / Board B)

Kart lap timer: Board A transponder (125 kHz receiver, ESP32-C3-WROOM-02-N4),
Board B finish exciter/decoder (IR2104 + ESP32-S3-MINI-1). EasyEDA Pro, JLCPCB PCBA.
Active baseline: **Board A v6.7b** in `hardware/board-a/output/v6.7b-20261223/`.
Board B v5.5 is **postponed by owner** — never resume/re-pitch until owner reopens it.

## Locked architecture (do not substitute without owner go)
- Board A: 58.00 x 38.00 mm, 4-layer `JLC04161H-7628`, Economic PCBA, top-side SMT.
- MCU A: `ESP32-C3-WROOM-02-N4` (`C2934560`, Economic, castellated). Never MINI-1 (Standard-only).
- AFE: MCP6022 + LM393, BPF gain 10.6x Q=4.1, tank L1 470 uH // C15 3.3 nF C0G (never X7R).
- v6.7b tuning: R18B 3.6k `C22980`, R20 8.87k `C23248`, C20/C21 `C1517809` (C0G +/-1%).
- USB: W/S 9.5/5.5 mil, skew 0.0000 mm, Zdiff model 88.37 ohm. No impedance control, no POFV.
- Antenna keepout: 0% copper on 4 layers, ground setback 6.48-6.51 mm, notch stays clear.
- DNP hand-solder: L1 ferrite (Board A). CPL rows without BOM (L1 + test points) are intentional.
- Board B: 88.00 x 58.00 mm, ESP32-S3-MINI-1, IR2104 exciter; manual edits are deliberate, preserve them.

## Hard operating rules
1. **Single-writer EasyEDA:** one writer at a time (Muse / agy / Gemini). On `LOCKED_BY`, stop and report.
2. **No assumptions:** verify values/pins/coordinates against datasheets or the contract.
   Label every number `measured`, `from owner`, or `estimate`. Never invent LCSC codes, stock, or prices.
3. **Persistence:** journal before/after every EasyEDA write; GUI Ctrl+S + cold reopen is mandatory.
   The ee-mcp GUI "Disconnected" flag is a false local read — check the bridge, do not restart first.
4. **No side effects:** never order, spend, or `git push` without explicit owner approval.
   Revised exports get a new folder/filename; never overwrite a released bundle.
5. **Schematic readability is a requirement,** not cosmetics: another engineer must be able to read it.
   Never claim a quality grade from ERC/DRC metrics alone — owner judges from renders.
6. **Definition of done:** `make check` exits 0 + screenshot/render verified by owner.

## Phase skills (load ONLY the one matching your ticket)
| Phase | Skill | Use when |
|---|---|---|
| 0. Spec | `skills/spec-grill.md` | New revision/feature scope, ticket breakdown |
| 1. Parts | `skills/part-scout.md` | LCSC/datasheet screening, cheap-first, Basic-first |
| 2. Review | `skills/pcb-review.md` | Schematic readability, ERC/DRC, pours, keepouts |
| 3. Box | `skills/box-fit.md` | Enclosure/mounting against the contract |
| 4. Release | `skills/release-pack.md` | Cold reopen, export bundle, SHA-256, checkout gate |

## Source of truth
- Interface: `hardware/interface-contract.json`
- Board A gate: `hardware/board-a/output/v6.7b-20261223/STATUS.md`
- Checkout: `docs/checkout-board-a.md`
- Full EasyEDA playbook (reference only, do not preload): `/data/home/pcb-playbook/PLAYBOOK.md`
