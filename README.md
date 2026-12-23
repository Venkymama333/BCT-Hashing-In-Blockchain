# Hashing in Blockchain

A small command line program that shows how SHA-256 hashing links blocks together and exposes changes to stored data. It is the code from Section 4.2 of the PBL report.

## Run

Needs Python 3.10 or later. No packages to install.

```
python hashing_demo.py
```

## Functions

| Function | Purpose |
|---|---|
| `sha256` | Returns the SHA-256 digest of a text as 64 hexadecimal characters |
| `block_hash` | Hashes every field of a block except its own stored hash |
| `mine` | Increases the nonce from 0 until the block hash starts with `000` |
| `validate` | Checks the index, previous hash, stored hash and `000` prefix of every block |

## Expected output

```
HASHING EXPERIMENT
Blockchain: 625da44e4eaf58d61cf048d168aa6f5e492dea166d8bb54ec06c30de07db57e1
blockchain: ef7797e13d3a75526946a3bcf00daec9fc9c9c4d51ddc7cc5df888f74dd434d1
Changed bits: 130 / 256
Repeated input matches: True

MINED BLOCKS
Block 0 | nonce: 992
0002a40cbdaefcacc828cda8dd27d37745a4137df13899a27f6c4055950331f8
Block 1 | nonce: 3126
000ea36cefec871b7de284d93b0d60e8efac66f3962f9bca990ec84126bec238
Block 2 | nonce: 1763
000cb452cd93104b0fa36643cfb609ba42b5d689bf26c20a77c7b1a31631f9b8
Original chain valid: True

TAMPER TESTS
Edited data valid: False
Rehashed edited block valid: False
Remined middle block valid: False
Rebuilt suffix valid locally: True
Changed tip: True
```

The output is the same on every run because the inputs are fixed and the nonce always starts at 0.

## Limitations

This is a learning model, not a real blockchain. It has no network, consensus, digital signatures, balance checks or saved data. The rebuilt chain passes validation because one program can rewrite its whole local history; a real blockchain relies on consensus or a trusted reference to reject that.
