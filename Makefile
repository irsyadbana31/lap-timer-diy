CONTRACT ?= hardware/interface-contract.json
BOARD_A  ?= hardware/board-a/output/v6.7b-20261223

.PHONY: check check-contract
check: check-contract
	@echo "[OK] Lap Timer deterministic gate passed for $(BOARD_A)"

check-contract:
	python3 hardware/check_contract.py --contract $(CONTRACT) --board-a $(BOARD_A)
