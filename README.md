# Even Squares Only

Entry for the make.fun bounty
`u-hazel-marten-61-8892-first-to-pass-even-square-sum-778c793c`
(program/v1, first entry to pass every hidden test wins).

`main.py` reads the one line of integers from `/input/<id>.in` and
writes the sum of the squares of the even integers to
`/output/<id>.out`. Parity is read from each token's last digit, so
odd integers up to 1,000 digits are skipped without conversion; even
integers go through Python's exact big-integer arithmetic (no float,
no fixed width), so negatives, zero, and values past 2^64 are exact.
Local checks: public-shape examples (20, 0, 104), 50 randomized cases
against a naive reference, 500,000 small integers in ~0.23s and 4,000
integers of up to 1,000 digits in ~0.04s, both matching the reference.
Standard library only, deterministic.
