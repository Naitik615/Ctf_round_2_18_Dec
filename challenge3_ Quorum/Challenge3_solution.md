# Challenge 2 — Quorum

## Question

The prize vault key is split between five custodians. Any three of them can open the vault; two on their own should learn nothing. To be extra careful, the shares are dealt again every hour. Meera and Kabir kept every share they were ever given, and nobody else is willing to help. Open the vault anyway.

Flag format: Shaastra{...} (case-sensitive)

## How did I solved it

--- Files found
quorum.py — The secret sharing scripts
shares_meera.csv — 1,080 hourly shares saved by Meera (x = 2)
shares_kabir.csv — 1,080 hourly shares saved by Kabir (x = 5)
vault.enc

--- What was wrong

    The 32-byte vault key is split among 5 people so that any 3 can unlock it, and 2 people learn nothing. Every hour, new random shares are generated for the same vault key.
    However, quorum.py has a subtle bug when picking the two random numbers (a1 and a2) used to hide each byte of the key:

    [ 1 + secrets.randbelow(255) ]

    This picks a number from 1 to 255—meaning the random number can NEVER be 0.

    Because a1 and a2 are never zero, if we combine Meera's share and Kabir's share in two specific ways (one that cancels out a2, and one that cancels out a1), each hour gives us two values that the real key byte can NEVER be. Over 1,080 hours (2,160 elimination clues per byte), every single wrong number from 0 to 255 gets crossed off—leaving only the true key byte!


-- How It Was Solved (AI-Assisted Script)

I Take help of Geminie to initally frame this ,but was gettign no direct response due to security, or guideleines issue. a Python script that reads Meera's and Kabir's 1,080 shares, computes the two "impossible" values for each key byte every hour, eliminates them from 0..255, reconstructs the 32-byte key from the single remaining value per byte, and decrypts vault.enc.
(quorum.py)



--- Output & Flag

Running the script narrowed every single one of the 32 bytes down to exactly 1 candidate, recovering the key 26974403911edd1dd5a2bbbe529716838a31412a8ecc058df622e15d4d327a23, and unlocked vault.enc

PRIZE VAULT // release code
code: Shaastra{never.zero.is.never.random.c58e}
Change the code after the ceremony.

## Flag

Final flag found - Shaastra{never.zero.is.never.random.c58e}
