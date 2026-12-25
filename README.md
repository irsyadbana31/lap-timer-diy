# Lap Timer DIY — Board A / Board B

Hybrid kart lap-timing system (GEGAZ), designed in EasyEDA Pro, fabricated/assembled at JLCPCB.

- **Board A — transponder (receiver):** 125 kHz pickup front-end (MCP6022 + LM393),
  ESP32-C3-WROOM-02-N4 (`C2934560`), TP4056 charging, 1S LiPo.
  Current release **v6.7b** (23 Dec 2026): 58.00 x 38.00 mm, 4-layer, ERC 0/0, DRC 0/0,
  net parity 44/44, cold reopen passed. Not yet ordered.
- **Board B — finish unit:** loop exciter (IR2104) + decoder (ESP32-S3-MINI-1),
  88.00 x 58.00 mm, 4-layer. Current release **v5.5**, postponed by owner decision
  (21 Dec 2026) — do not resume or re-pitch until the owner reopens it.

## Layout
- `AGENTS.md` — agent router and hard rules (read first, keep under 60 lines)
- `skills/` — one skill per phase; load only the skill matching the active ticket
- `hardware/interface-contract.json` — locked mechanical/electrical interface
- `hardware/board-a/output/` — versioned release bundles (Gerber, BOM, CPL/PnP, netlist, manifest)
- `hardware/board-b/` — Board B status and specs
- `docs/` — checkout checklist and gate reports

## Gate
`make check` must exit 0 before any release claim. It verifies the contract against
the release bundle: board outline, CPL count/side/bounds, BOM rows/quantity, locked
parts, and manifest SHA-256. It does **not** verify live ERC/DRC in EasyEDA —
that still needs the GUI + cold reopen (see `skills/pcb-review.md`).
