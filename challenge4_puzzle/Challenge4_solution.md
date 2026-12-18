# Challenge 2 — Quorum

## Question

You wake up inside a dark labyrinth with no map and no binary—only a live terminal to the server. Navigate step by step using w, s, a, and d, and pay close attention to every response you get back.

Some directions are blocked by walls, others let you move forward and backtrack, and certain wrong turns will end your run on the spot. Find a safe route to the exit to claim the flag.

Connect to the live service: nc 34.100.195.217 5002

Flag format: Shaastra{...}

## How did I solved it

--- Files found
bananino - a linux executable file 

--- What was wrong

    Since we can't read the source code directly, I disassembled bananino (using objdump) to see how it checks the license key. Inside the program, it checks four simple rules:

    Length: The key must be exactly 12 characters long.
    Allowed characters: Every character must be an uppercase letter (A–Z) or a digit (0–9).

    Chain math rule: Each pair of neighboring characters must follow (3 * key[i] + key[i + 1]) mod 256 == target[i], matching an 11-byte list stored in the program. Because of this rule, as soon as you pick the first character, all 11 remaining characters are forced automatically!
    Checksum: XORing all 12 characters together must equal 9 (0x09).

    Once the key passes, the program XORs a hidden 32-byte array with the key and 7 * i to print the flag.


-- How It Was Solved (AI-Assisted Script)

    SInstead of guessing 36^12 combinations, there are only 36 possible first characters (A–Z and 0–9). I asked AI to write a Python script that tries each of those 36 starting characters, calculates the rest of the 12-character key using the chain rule, checks the XOR rule, and decodes the flag:

chat session link - https://share.gemini.google/32F6IxH0vEiM

--- Output & Flag

Exit reached! Flag: Shaastra{y0u_3sc4p3d_th3_gl4d3_n0w_run_m4z3_runn3r}

## Flag

Final flag found - Shaastra{y0u_3sc4p3d_th3_gl4d3_n0w_run_m4z3_runn3r}
