#!/bin/sh
# Prepares a fresh Linux session. Needs only npm, pip and ffmpeg.
set -e
cd "$(dirname "$0")/.."; mkdir -p .voice/js .voice/w
pip install -q --break-system-packages skia-python pillow numpy onnxruntime espeakng-loader phonemizer-fork 2>&1 | grep -v WARN || true
pip install -q --break-system-packages --no-deps kokoro-onnx==0.7.0 2>&1 | grep -v WARN || true
cd .voice; [ -f model.onnx ] || { npm pack kokoro-js@1.2.1 kokoro-q8-shards@1.0.0 >/dev/null 2>&1; tar xzf kokoro-js-1.2.1.tgz -C js; tar xzf kokoro-q8-shards-1.0.0.tgz -C w; cat w/package/kokoro-q8.part*.bin > model.onnx; echo "fbae9257e1e05ffc727e951ef9b9c98418e6d79f1c9b6b13bd59f5c9028a1478  model.onnx" | sha256sum -c; }
echo ready
