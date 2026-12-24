Affine extensions in Nagy and Weiner’s projective 2-Sidon problem over F₁₇. A parity proof revisiting Al-Seraji’s classification
Haobo Ma and Wenlin Zhang, 2026. CC BY 4.0.

Build note.tex with Tectonic 0.17.0 by running
    tectonic note.tex
Alternatively run pdflatex note.tex twice. The bibliography is inline.

For the independent finite check, run
    python3 check.py
Python 3.9 or newer suffices, with the standard library.

The integer 17 denotes infinity. The program enumerates nonsingular
symmetric forms up to scaling, excludes the unions of three disjoint
solution pairs, and checks all six- and seven-point sets. It independently
generates fractional linear permutations and compares their orbits to
the tables in the proof. Expect 4896 good six-sets, 3264 avoiding infinity,
and zero good seven-sets. The witness has 0, 1 and 2 solution pairs for
94, 150 and 45 forms respectively. The linked Lean declarations in the
note cover the affine witness and the universal affine bound.

The proof of the affine classification and extension counts is in Corollary 3.
The additional checks give 12 classes of size 272. Among five-point sets,
272, 1496, 1360 and 3060 admit respectively 1, 2, 3 and 4 affine extensions.
