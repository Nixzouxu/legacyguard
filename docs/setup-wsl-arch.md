# Development environment (WSL2 + Arch Linux)

Tested layout:

- Repo on the Windows drive: `C:\Users\<name>\Documents\LegacyGuard` (`/mnt/c/...` in WSL).
- Virtualenv on the Linux filesystem: `~/.venvs/legacyguard`, Python 3.12 installed with `uv`.
- `/etc/wsl.conf`: systemd enabled, automount option `metadata`.
- Docker engine runs inside Arch; Mythril is meant to run in Docker.
- solc versions are managed with `solc-select`.

Notes:

- Arch ships a very recent Python (3.14 at the time of writing). Dependencies such as
  Slither and Z3 are tested here with Python 3.12 from `uv`.
- Keep the repo out of OneDrive-synced folders.
- `.gitattributes` and `.editorconfig` enforce LF line endings.
- If git or pip feel slow on `/mnt/c`, clone the repo into `~/projects` and work there.
- Commit from the WSL terminal with the venv active so pre-commit hooks find their Python.
