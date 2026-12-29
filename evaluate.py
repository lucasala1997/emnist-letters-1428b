"""Check the digest of frozen.py, then score it on the EMNIST Letters test split.

Usage: python evaluate.py --data DIR [--readable]
DIR must contain test-images.gz and test-labels.gz (the gzipped IDX files).
Nothing is executed if a digest does not match.
"""
import argparse
import ast
import gzip
import hashlib
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
MODEL_SHA = "ae13a67b93f9dff26740dc5b989a4fb00aa8331800aa86b50a5242620f2e247e"
DATA_SHA = {
    "test-images.gz": "50f0e93d75b99b463e9760b8345866f22587fa2c2fba472730a5ba09c693412d",
    "test-labels.gz": "924955c31fe7fd809b7303b5c0141282955f4b8390c74cdfd5d80435e0f4b4cb",
}


def checked(path, sha):
    data = path.read_bytes()
    if hashlib.sha256(data).hexdigest() != sha:
        raise SystemExit(f"SHA-256 mismatch: {path.name}. Stopping before execution.")
    return data


def weights(source):
    """Return the longest string or bytes constant, without executing the source."""
    values = [n.value for n in ast.walk(ast.parse(source))
              if isinstance(n, ast.Constant) and isinstance(n.value, (str, bytes))]
    best = max(values, key=len)
    return best.encode("latin1") if isinstance(best, str) else best


def score(code, images, labels):
    hits = 0
    for image, label in zip(images, labels):
        env = {"X": image}
        exec(code, env)
        hits += int(env["p"] == label)
    return hits


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--data", type=Path, required=True)
    ap.add_argument("--readable", action="store_true", help="score frozen_readable.py instead")
    args = ap.parse_args()

    source = checked(HERE / "frozen.py", MODEL_SHA)
    if args.readable:
        readable = (HERE / "frozen_readable.py").read_bytes()
        if weights(readable) != weights(source):
            raise SystemExit("frozen_readable.py does not hold the same weights as frozen.py.")
        source = readable
    x = gzip.decompress(checked(args.data / "test-images.gz", DATA_SHA["test-images.gz"]))
    y = gzip.decompress(checked(args.data / "test-labels.gz", DATA_SHA["test-labels.gz"]))
    images = np.frombuffer(x, np.uint8, offset=16).reshape(-1, 28, 28).transpose(0, 2, 1)
    labels = np.frombuffer(y, np.uint8, offset=8).astype(int) - 1
    code = compile(source, "letters", "exec")

    u = np.random.default_rng(1729).random(images.shape, dtype=np.float32)
    noisy = np.where(u < 0.1, 0, np.where(u >= 0.9, 255, images)).astype(np.uint8)
    for name, batch in (("clean", images), ("impulse noise 20%", noisy)):
        hits = score(code, batch, labels)
        print(f"{name}: {hits}/{len(labels)} = {100 * hits / len(labels):.4f}%")


if __name__ == "__main__":
    main()
