"""Read P829 as data and check 924 symbolic shortcut trajectories on the supplied cofactor residue.

Run from any directory with Python and PyMuPDF. No attached code is executed.
"""
from csv import DictReader
from hashlib import sha256
from io import BytesIO, StringIO
import json
from pathlib import Path
from zipfile import ZipFile

import fitz

ROOT = Path(__file__).resolve().parents[1]
PAPER = ROOT / "corpus/pdf/b791d8b2f90a026979042c67e7b598a4.pdf"
PDF_HASH = "f8e7ce1428d0f50ad0e211a9acf2bfc541835c3c0fd410702f7aae40d648061b"
ARCHIVE = "Original-radius-and-924-heads-revised.zip"
ZIP_HASH = "7abaee68e9666dde7adb0ae2c2b00563311a8a00e3bab2bb684bbdb98d7bfbfb"
CERT = "ORDINARY-ALL.json"


def roster(z, file):
    names = set()
    for row in DictReader(StringIO(z.read(file).decode("utf-8-sig")), delimiter="\t"):
        if file == "BOARD.tsv":
            name = row["piece"]
            s = int(row["u_step_0_for_point"])
        else:
            name = (int(row["k"]), int(row["ell"]))
            s = int(row["u_step"])
        a = int(row["u_first"])
        assert name not in names and a >= 0 and s >= 0
        names.add(name)
        yield name, a, s


def advance(state, steps):
    # state represents A+B*t for every natural t, plus odd-step count.
    A, B, odds = state
    for _ in range(steps):
        assert A > 0 and B > 0 and B % 2 == 0
        if A % 2:
            A, B, odds = (3*A+1)//2, 3*(B//2), odds+1
        else:
            A, B = A//2, B//2
    return A, B, odds


def point(x, steps):
    odds = 0
    for _ in range(steps):
        assert x > 1
        if x % 2:
            x = (3*x+1)//2
            odds += 1
        else:
            x //= 2
    assert x == 1
    return steps, odds


def check():
    if not __debug__:
        raise RuntimeError("Assertions must be enabled")
    pdf = PAPER.read_bytes()
    assert sha256(pdf).hexdigest() == PDF_HASH
    with fitz.open(stream=pdf, filetype="pdf") as doc:
        src = doc.embfile_get(ARCHIVE)
    assert sha256(src).hexdigest() == ZIP_HASH
    with ZipFile(BytesIO(src)) as z:
        names = z.namelist()
        assert len(names) == len(set(names))
        manifest = {}
        for line in z.read("RELEASE.sha256").decode("ascii").splitlines():
            digest, name = line.split(maxsplit=1)
            assert name not in manifest and sha256(z.read(name)).hexdigest() == digest
            manifest[name] = digest
        assert len(manifest) == 46 and {CERT, "BOARD.tsv", "SIGNED.tsv"} <= manifest.keys()
        cert = json.loads(z.read(CERT))
        board, signed = [list(roster(z, f)) for f in ("BOARD.tsv", "SIGNED.tsv")]
    assert len(board) == 40 and len(signed) == 423
    assert [(name, a) for name, a, s in board + signed if s == 0] == [("Point", 10224495779)]
    buyer = 82+576*10224495779
    p, q = point(buyer, 236), point(9*buyer-1, 125)
    assert buyer == 5889309568786 and p == (236, 122) and q == (125, 50)
    H, r = cert["clock"], int(cert["word_hex"], 16)
    assert (cert["original_offset"], cert["original_modulus"]) == (0, 1)
    assert H == 1650 and 0 <= r < 2**H
    rows = [(a, s) for _, a, s in board + signed if s]
    low, units, states = [], [], []
    for a, s in rows:
        b = 82+576*(a+s*r)
        for head, stride in ((b, 576*s), (9*b-1, 9*576*s)):
            h = (stride & -stride).bit_length()-1
            assert stride % (2**h) == 0 and (stride >> h) % 2 == 1
            low.append(h)
            units.append(stride >> h)
            states.append(advance((head, stride << H, 0), h))
    assert len(rows) == 462 and len(states) == cert["head_count"] == 924
    assert low == cert["low_clocks"]
    # After the initial clocks, all heads use the same free t. Equality
    # of their (A,B) pairs detects equality of the actual affine maps.
    count = lambda ss: len({(A, B) for A, B, _ in ss})
    assert count(states) == 922 and len(cert["phases"]) == 311
    elapsed = 0
    for start, length, before, after in cert["phases"]:
        assert start == elapsed and 0 < length <= H-elapsed
        assert count(states) == before and after < before
        states = [advance(state, length) for state in states]
        assert count(states) == after
        elapsed += length
    assert elapsed == H and count(states) == 1
    for unit, (A, B, odds) in zip(units, states):
        assert A == int(cert["common_intercept_hex"], 16)
        assert B == unit*3**odds == int(cert["common_slope_hex"], 16) == 3**844
    clocks = [H+h for h in low]
    odd_counts = [v[2] for v in states]
    assert (min(clocks), max(clocks)) == (1657, 1798)
    print("verified manifest entries", len(manifest), "certificate sha256", manifest[CERT])
    print("rows", len(rows), "heads", len(states), "phases", len(cert["phases"]), "maps", 922, "to", count(states))
    print("symbolic steps", sum(clocks), "clocks", min(clocks), max(clocks), "odds", min(odd_counts), max(odd_counts))
    print("r bits", r.bit_length(), "A bits", states[0][0].bit_length(), "common slope 3^844")
    print("point", buyer, "first clocks and odd counts", p, q)


if __name__ == "__main__":
    check()
