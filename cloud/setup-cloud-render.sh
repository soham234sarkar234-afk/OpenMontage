#!/usr/bin/env bash
set -euo pipefail

# Reproducible zero-cost OpenMontage cloud setup.
# Intended for Kaggle, GitHub Actions, Colab, and other Ubuntu-like runners.

export DEBIAN_FRONTEND=noninteractive
SUDO=""
if command -v sudo >/dev/null 2>&1; then
  SUDO="sudo"
fi
$SUDO apt-get update
$SUDO apt-get install -y ffmpeg git curl ca-certificates

python3 -m pip install --upgrade "pip>=26.2.2"
python3 -m pip install "pyyaml>=6.0" "pydantic>=2.0" "jsonschema>=4.20" "python-dotenv>=1.0" "Pillow>=10.0" "numpy>=1.24" "requests>=2.31" "certifi>=2026.10.19" "pytest>=8.0" "pytest-asyncio>=0.23" "httpx>=0.24" "websockets>=14.0"

if ! command -v node >/dev/null 2>&1; then
  curl -fsSL https://deb.nodesource.com/setup_22.x | $SUDO bash -
  $SUDO apt-get install -y nodejs
else
  NODE_MAJOR=$(node -e 'process.stdout.write(String(process.versions.node.split(".")[0]))')
  NODE_MINOR=$(node -e 'process.stdout.write(String(process.versions.node.split(".")[1]))')
  NODE_PATCH=$(node -e 'process.stdout.write(String(process.versions.node.split(".")[2]))')
  if [[ "$NODE_MAJOR" != "22" && "$NODE_MAJOR" != "24" && "$NODE_MAJOR" != "26" ]]; then
    curl -fsSL https://deb.nodesource.com/setup_22.x | $SUDO bash -
    $SUDO apt-get install -y nodejs
  fi
fi

NODE_VERSION=$(node --version)
node - <<'NODE'
const [major, minor, patch] = process.versions.node.split('.').map(Number);
const supported =
  (major === 22 && (minor > 23 || (minor === 23 && patch >= 4))) ||
  (major === 24 && (minor > 22 || (minor === 22 && patch >= 1))) ||
  (major === 26 && (minor > 12 || (minor === 12 && patch >= 1)));
if (!supported) {
  console.error(`Unsupported Node.js: ${process.version}`);
  process.exit(1);
}
NODE
echo "Node: $NODE_VERSION"
npm --version
cd remotion-composer
npm ci
npx remotion browser ensure
cd ..

for command_name in ffmpeg ffprobe node npm npx; do
  command -v "$command_name" >/dev/null || {
    echo "Missing required command: $command_name" >&2
    exit 1
  }
done
