# Release pack

Cold reopen first. Export Gerber/BOM/CPL/netlist into a NEW versioned folder, write manifest.json with SHA-256 of every file, run `make check`, re-verify live stock of locked/new parts at checkout, and follow docs/checkout-board-a.md. Never order or push without explicit owner approval.

Rules: single EasyEDA writer; no assumptions (label measured/from owner/estimate); journal writes; definition of done = `make check` exit 0 + owner-verified render.
