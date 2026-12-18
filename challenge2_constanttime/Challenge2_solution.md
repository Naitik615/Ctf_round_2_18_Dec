# Challenge 2 — constanttime

## Question

After a cache-timing audit, an engineer rewrote AES so the S-box is computed with bit operations instead of a lookup table. They also removed "the slow part". The team encrypted a public memo and the prize-vault code with the new library and the same key. The key is gone, but the files are not.

Flag format: Shaastra{...} (case-sensitive)

## How did I solved it

--- Files found
ctaes.py ,memo.txt, memo.txt.enc , vault.txt.enc (files locked with key)

--- What was wrong

    Real AES is secure because one of its steps (called the S-box) uses a special, complicated math curve (GF(2^8) inversion) that scrambles bits in a non-linear way—meaning you can't work backward using simple algebra.

    In ctaes.py, the engineer deleted that "slow" math step and kept only simple bit shifts and XORs. Without that non-linear step, the whole encryption turns into a straight-line math puzzle (a linear system of 128 yes/no equations). Since we already have one unlocked example (memo.txt) and its locked version (memo.txt.enc), we can solve the equations backward to find the exact secret key.


-- How It Was Solved (AI-Assisted Script)

I Take help of Geminie to initally frame this ,but was gettign no direct response due to security, or guideleines issue. for a Python script that treats ctaes.py as a system of 128 bit equations, uses memo.txt + memo.txt.enc to solve for the 128-bit key (using Gaussian elimination), verifies the key on memo.txt.enc, and then unlocks vault.txt.enc.
(ctaes.py)


--- Output & Flag

Running the script recovered the key 76bba2c68c5ad5edb0aa0eef76413e46, confirmed it decrypted memo.txt.enc back to memo.txt, and unlocked vault.txt.enc:

PRIVATE // prize vault release code
code: Shaastra{no.inverse.no.nonlinearity.no.secret.a6d3}
do not forward.

## Flag

Final flag found - Shaastra{no.inverse.no.nonlinearity.no.secret.a6d3}
