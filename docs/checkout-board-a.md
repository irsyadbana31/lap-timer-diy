# Board A checkout checklist (v6.7b)

Not ordered yet. At checkout, re-verify live stock/price — dated figures go stale.

- Upload: Gerber bundle `hardware/board-a/output/v6.7b-20261223/gerber/`, `bom.csv`, `pnp.csv` (CPL).
- CPL rows without BOM (L1 DNP hand-solder + test points) are intentional — click Continue.
- Yellow exclamation marks (e.g. C28260 / C20917 / U9 C2934560) = manual footprint/comment
  confirmation, not out-of-stock. Tick them manually before NEXT.
- Settings: PCBA **Economic**, qty 5, Specify Stackup Yes -> **JLC04161H-7628**,
  Via Covering **Tented**, Confirm Production file **Yes**, green mask, 1.6 mm, HASL.
- Rails 5 mm, tabs must not cross the antenna notch.
- **No** impedance control, **no** POFV.
- Confirm in matching: U9=C2934560, R18B=C22980, R20=C23248, C20/C21=C1517809, C15=C28260.
- Bench scope check (BPF fpeak/gain/Q, tank, dynamic range) is still owed after assembly.
