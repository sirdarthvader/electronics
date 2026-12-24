# Run from this folder, for example:  make upload P=01-blink
PORT ?= $(firstword $(wildcard /dev/cu.usbmodem*) $(wildcard /dev/cu.usbserial*) $(wildcard /dev/cu.wchusbserial*))
DIR := projects/$(P)
LIBS := $(if $(wildcard libraries),--libraries libraries)

.PHONY: help list new build upload monitor lsp need-project need-port

help:
	@echo "make list                 show all projects"
	@echo "make new P=02-led         start a new project"
	@echo "make build P=01-blink     check that the program builds"
	@echo "make upload P=01-blink    build it and load it onto the board"
	@echo "make monitor              show the board's messages (Ctrl-C to stop)"
	@echo "make lsp P=01-blink       refresh nvim's error checking for a project"

list:
	@ls projects

new:
	@./scripts/new.sh "$(P)"
	@$(MAKE) lsp P="$(P)"

build: need-project
	arduino-cli compile $(LIBS) $(DIR)

upload: need-project need-port
	arduino-cli compile $(LIBS) --upload -p $(PORT) $(DIR)

monitor: need-port
	arduino-cli monitor -p $(PORT) --config baudrate=115200

lsp: need-project
	@python3 scripts/lsp.py $(DIR)

need-project:
	@test -n "$(P)" && test -d "$(DIR)" || { echo "Name a project, like P=01-blink. Projects:"; ls projects; exit 1; }

need-port:
	@test -n "$(PORT)" || { echo "No board found. Is it plugged in?"; exit 1; }
