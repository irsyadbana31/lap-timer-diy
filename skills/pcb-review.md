# PCB review

Check schematic readability first (zones, labels, no overlapping annotation), then ERC/DRC, pours, antenna keepout 0% copper, USB skew, silk bounds, pad-pair overlaps. ERC/DRC 0/0 alone is not a pass. GUI Ctrl+S + cold reopen, then re-check. Owner judges quality from renders; never self-award a grade.

Rules: single EasyEDA writer; no assumptions (label measured/from owner/estimate); journal writes; definition of done = `make check` exit 0 + owner-verified render.
