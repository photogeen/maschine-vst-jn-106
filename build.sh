#!/bin/sh
set -eu
cd "$(dirname "$0")"
python3 params.py
mkdir -p target/engine
./zigcc -c -std=gnu++17 -I. -Iupstream/src -O3 -fPIC -fvisibility=hidden -DKR106_SKIP_IDLE_VOICES bridge.cpp -o target/engine/jn.o
zig ar rcs target/engine/libjn.a target/engine/jn.o
export CARGO_TARGET_X86_64_UNKNOWN_LINUX_GNU_LINKER="$PWD/zigcc"
cargo build --locked --release --target x86_64-unknown-linux-gnu --lib --example probe
dest="SD/Native Instruments/VST/JN-106.vst3/Contents/x86_64-linux"
mkdir -p "$dest"
cp target/x86_64-unknown-linux-gnu/release/libjn106.so "$dest/JN-106.so"
