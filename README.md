# A 1,428-byte classifier for handwritten letters

`frozen.py` classifies one 28×28 handwritten letter (A–Z). Its 1,428 bytes hold the imports, the weights, the weight
decoder, the noise filter and the decision. They do not count the Python interpreter, NumPy, SciPy or the code that reads
the images.

| EMNIST Letters test split | Correct | Accuracy |
|---|---|---|
| Clean images | 18,909 / 20,800 | 90.91% |
| 20% impulse noise (seed 1729) | 17,763 / 20,800 | 85.40% |

**These results are exploratory.** The model was selected on a validation split of the training data, but earlier rounds
of the same project had already used this test split. The numbers do not support a claim of a record or of statistical
superiority over other models.

## Files

| File | Content |
|---|---|
| `frozen.py` | the frozen model, raw Latin-1 bytes. Do not open and save it in an editor |
| `frozen_readable.py` | the same weights and operations with escaped bytes, for reading |
| `evaluate.py` | checks the SHA-256 digests, then scores the model |
| `SHA256SUMS` | expected digest of `frozen.py` |
| `LICENSE.md` | license of this project |
| `THIRD_PARTY_NOTICES.md` | license of TinyAZ |

## Check and run

```bash
pip install -r requirements.txt
shasum -a 256 -c SHA256SUMS
python evaluate.py --data path/to/emnist
```

The data folder must contain the gzipped IDX files of the EMNIST Letters test split, named `test-images.gz` and
`test-labels.gz`. They are not included here. `evaluate.py` stops before it runs anything if a digest does not match.

To classify one image, pass a `uint8` 28×28 array, upright, with light strokes on a black background:

```python
from pathlib import Path
env = {"X": image}
exec(compile(Path("frozen.py").read_bytes(), "letters", "exec"), env)
print(chr(65 + int(env["p"])))
```

This runs `frozen.py` as Python code. Check its digest first, and never run a model file that someone else sends you.

## Credits

- Data: EMNIST Letters, from Cohen, Afshar, Tapson and van Schaik, *EMNIST: an extension of MNIST to handwritten letters*
  (2017).
- Code structure: `frozen.py` follows [TinyAZ](https://github.com/xvhuan/TinyAZ) (MIT License, see
  `THIRD_PARTY_NOTICES.md`). The spatial pooling, the orientation features and the decision differ from it mainly in their
  constants. This model adds the contrast normalization, the noise filter, the centering of the features and a different
  coding of the weights.

## License

[PolyForm Noncommercial 1.0.0](LICENSE.md). You may use, change and share this project for free for any noncommercial
purpose, such as research, teaching and personal projects. Commercial use is not allowed. For a commercial license,
contact the author. The TinyAZ license in `THIRD_PARTY_NOTICES.md` still applies to the parts that come from TinyAZ.
