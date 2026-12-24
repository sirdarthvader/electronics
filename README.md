# Electronics

My ESP32-S3 learning projects, all in one repo. Each folder in `projects/` is a separate program for the board.

## Layout
```
projects/     one folder per project: the program, its board settings and a README
notes/        daily reports and homework
scripts/      helpers used by the Makefile
libraries/    code shared between projects (add it when two projects need the same code)
Makefile      the commands below
```

## Commands
Run these from the top folder.

| Command | What it does |
|---|---|
| `make list` | Show all projects |
| `make new P=02-led` | Start a new project |
| `make build P=01-blink` | Check that the program builds |
| `make upload P=01-blink` | Build it and load it onto the board |
| `make monitor` | Show the board's messages (Ctrl-C to stop) |
| `make lsp P=01-blink` | Refresh nvim's error checking, after adding a file or library |

If an upload cannot connect: hold BOOT, tap RST, release BOOT, upload again, then tap RST.

## Set up a new Mac
```bash
brew install arduino-cli
arduino-cli config init
arduino-cli config add board_manager.additional_urls https://espressif.github.io/arduino-esp32/package_esp32_index.json
arduino-cli core update-index
arduino-cli core install esp32:esp32@4.0.0
make lsp P=01-blink
```
The ESP32 support takes about 9 GB. For nvim, `.ino` files need to open as C++ with `clangd` turned on.

## Rules
- Number projects in order: `01-blink`, `02-led`.
- Put Wi-Fi passwords and keys in a file called `secrets.h`. Git ignores it, so it is never published.
