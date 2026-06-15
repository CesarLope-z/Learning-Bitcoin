# Cubo Bitcoin Workshop: Student Setup

This guide explains how to start the workshop Docker environment on Windows, macOS, or Linux.

You have two setup options:

- **Option A: Docker Hub**, recommended if you have a reliable internet connection.
- **Option B: Download a `.tar` image file**, useful if the instructor distributes the image through Google Drive or another file-sharing service.

Both options create the same workshop environment.

## 1. Install Docker

### macOS

Install Docker Desktop:

https://www.docker.com/products/docker-desktop/

Use the correct installer for your Mac:

- Apple Silicon Mac, such as M1, M2, M3, or M4: Apple chip installer
- Older Intel Mac: Intel chip installer

### Windows

Install Docker Desktop:

https://www.docker.com/products/docker-desktop/

Use the WSL2 backend when Docker Desktop asks. Make sure Docker Desktop is using **Linux containers**, not Windows containers.

### Linux

Install Docker Engine and the Docker Compose plugin using the instructions for your distribution:

https://docs.docker.com/engine/install/

After installing Docker, check that these commands work:

```bash
docker --version
docker compose version
```

## 2. Prepare the workshop folder

Your instructor should give you a folder containing at least:

```text
docker-compose.yml
work/
```

The `work/` folder is where you put notebooks, Python files, and exercise files. Inside the Docker container, this folder appears as:

```text
/workspace
```

For example:

```text
work/TestNotebook.ipynb
```

will appear inside the container as:

```text
/workspace/TestNotebook.ipynb
```

## Option A: Use Docker Hub

Use this option if your `docker-compose.yml` contains:

```yaml
image: ckuemmerle/cubo-bitcoin-workshop:2026-06
```

Open a terminal in the workshop folder and run:

```bash
docker compose pull
docker compose up -d
```

Then open a shell in the container:

```bash
docker compose exec workshop bash
```

## Option B: Use a `.tar` image file

Use this option if your instructor gave you one of these files:

```text
cubo-bitcoin-workshop-2026-06-arm64.tar
cubo-bitcoin-workshop-2026-06-amd64.tar
```

Choose the correct file:

- Apple Silicon Mac, such as M1, M2, M3, or M4: `cubo-bitcoin-workshop-2026-06-arm64.tar`
- Intel Mac: `cubo-bitcoin-workshop-2026-06-amd64.tar`
- Windows PC with Intel or AMD processor: `cubo-bitcoin-workshop-2026-06-amd64.tar`
- Most Linux laptops/desktops with Intel or AMD processor: `cubo-bitcoin-workshop-2026-06-amd64.tar`
- ARM Linux machine: `cubo-bitcoin-workshop-2026-06-arm64.tar`

Put the `.tar` file in the workshop folder. Your `docker-compose.yml` should contain:

```yaml
image: cubo-bitcoin-workshop:2026-06
```

Load the image:

```bash
docker load -i cubo-bitcoin-workshop-2026-06-arm64.tar
```

or:

```bash
docker load -i cubo-bitcoin-workshop-2026-06-amd64.tar
```

Start the container:

```bash
docker compose up -d
```

Open a shell in the container:

```bash
docker compose exec workshop bash
```

## 3. Check that everything works

Inside the container, run:

```bash
workshop-versions
```

You should see Python, Bitcoin Core, `lnd`, and package checks.

Start Bitcoin Core on signet:

```bash
start-bitcoind -daemon
bitcoin-cli -signet -conf=/etc/bitcoin/bitcoin.conf getblockchaininfo
```

Check that no wallet was created automatically:

```bash
bitcoin-cli -signet -conf=/etc/bitcoin/bitcoin.conf listwallets
```

The expected output is:

```json
[]
```

## 4. Use JupyterLab

Inside the container, run:

```bash
start-jupyter
```
Untitled.ipynb

Then open this address in your browser:

```text
http://127.0.0.1:8888
```

Your exercise files should appear under `/workspace`.

## 5. Use VS Code or another IDE

You can edit files on your computer in the `work/` folder. The container sees the same files at `/workspace`.

In VS Code, you have two choices:

1. Open the local `work/` folder and edit files normally. Run them from Jupyter or from the container terminal.
2. Use the Dev Containers extension and open the full workshop folder that contains `docker-compose.yml`.

If VS Code attaches to the container and shows folders like `.bitcoin`, `.bitcoin-regtest`, and `.lnd`, it opened `/home/workshop`. Open this folder instead:

```text
/workspace
```

## 6. Day 2 regtest mode

The default Bitcoin Core setup uses signet. Some day 2 exercises need local block mining. For those, start the separate regtest node:

```bash
start-bitcoind-regtest -daemon
bitcoin-cli -regtest -datadir="$BITCOIN_REGTEST_DATA_DIR" -rpcuser=student -rpcpassword=student getblockchaininfo
```

Create wallets only when the exercise asks you to:

```bash
bitcoin-cli -regtest -datadir="$BITCOIN_REGTEST_DATA_DIR" -rpcuser=student -rpcpassword=student createwallet miner
```

## 7. Stop and restart

Stop the container:

```bash
docker compose down
```

Start it again:

```bash
docker compose up -d
```

To delete all local blockchain and wallet data for this workshop container, run:

```bash
docker compose down -v
```

Only use `docker compose down -v` if you want a full reset.

## Troubleshooting

If Docker says the image is missing:

- Docker Hub option: run `docker compose pull`.
- `.tar` option: run `docker load -i ...` again and confirm the Compose file uses `image: cubo-bitcoin-workshop:2026-06`.

If Jupyter does not open:

- Make sure the container is running with `docker compose ps`.
- Make sure `start-jupyter` is running inside the container.
- Open `http://127.0.0.1:8888`, not a different port.

If files do not appear in Jupyter:

- Put them in the local `work/` folder.
- Refresh Jupyter.
- Inside the container, run `ls /workspace`.
