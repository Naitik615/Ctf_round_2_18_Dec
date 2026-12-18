# Challenge 9 — Torsion

## Question

Reverse engineer torsion.bf (a Befunge-93 flag checker) using befunge.py and find the input flag that prints "Correct!".
Flag format: Shaastra{...}

## How did I solved it

--- Files found
README.md, befunge.py, torsion.bf (inside torsion.zip)

--- What was wrong

    torsion.bf is written in Befunge-93 (a 2D grid language) and uses the `p` instruction to rewrite its own code while running.

    Inside torsion.bf, two 32-character strings (letters A-P) encode the 32 target values after transformation:
    AJMFMOAMLMAEDGNHBACOFPPBKMJCENFJ
    MMENLGNMMBAAHMIIIGBPBDBMNLHLKDMN
    Each pair combines as: (ord(top) - 65) * 16 + (ord(bottom) - 65).

    By tracing the `p` instructions in a copy of befunge.py, the program modifies two cells while running:
    - (8, 10): changes the multiplication factor k (1 + previous_output % 9, starting at 3)
    - (4, 11): switches between addition and subtraction (even = +, odd = -)

    It runs 128 transformations (4 passes over the 32 characters):
    new = (k * current + sign * left * right + offset) % 251

    Since 251 is prime, k always has a modular inverse mod 251, so every step can be undone in reverse order (from step 127 back to step 0).

-- How It Was Solved (AI-Assisted Script)

    I traced the self-modifying `p` instructions to recover the offsets and reverse formula, then asked AI to write a Python solver to invert all 128 steps mod 251 and verified the output against the original befunge.py interpreter:
    (solve_torsion.py)

    "Write a Python script to extract the 32-byte target from torsion.bf, reconstruct the 128 offsets from the self-modifying p instructions, and reverse all 4 passes mod 251 to recover the input flag." 

chat session link - 

--- Output & Flag

$ python3 solve_torsion.py torsion.zip
Shaastra{s3lf_r3wr1t1ng_0pc0d3s}

$ echo 'Shaastra{s3lf_r3wr1t1ng_0pc0d3s}' | python3 befunge.py torsion.bf
Correct!

## Flag

Final flag found - Shaastra{s3lf_r3wr1t1ng_0pc0d3s}
