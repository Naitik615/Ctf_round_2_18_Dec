# Challenge 2 — Quorum

## Question
We found a license checker on a retired server. It refuses to say what a valid key looks like, but it clearly knows. Find a key it accepts and see what it hands out.

No server is involved. Everything you need is in the attached file.

Run it on Linux or WSL: chmod +x bananino && ./bananino

Rules:
No network access is needed for this challenge; do not attack the platform.
Brute-forcing the entire key space blindly will not work. Understand the program first.
The flag is printed by the program itself once you give it the correct input.
Flag format: Shaastra{...}

## How did I solved it

--- Files found
bananino  - a linux executable file 

--- What was wrong

    Since we can't read the source code directly, I disassembled bananino (using objdump) to see how it checks the license key. Inside the program, it checks four simple rules:

    Length: The key must be exactly 12 characters long.
    Allowed characters: Every character must be an uppercase letter (A–Z) or a digit (0–9).
    
    Chain math rule: Each pair of neighboring characters must follow (3 * key[i] + key[i + 1]) mod 256 == target[i], matching an 11-byte list stored in the program. Because of this rule, as soon as you pick the first character, all 11 remaining characters are forced automatically!
    Checksum: XORing all 12 characters together must equal 9 (0x09).

    Once the key passes, the program XORs a hidden 32-byte array with the key and 7 * i to print the flag.


-- How It Was Solved (AI-Assisted Script)

    Instead of guessing 36^12 combinations, there are only 36 possible first characters (A–Z and 0–9). I asked AI to write a Python script that tries each of those 36 starting characters, calculates the rest of the 12-character key using the chain rule, checks the XOR rule, and decodes the flag:
    (solve.py)

    "Write a Python script to find the valid 12-character license key (only A-Z and 0-9) where each pair satisfies (3 * key[i] + key[i+1]) & 0xFF == target[i] for target = bytes.fromhex("29ef35eb492ce61bea3124") and the XOR of all 12 bytes equals 0x09. Then decode and print the flag using (enc_flag[i] ^ key[i % 12] ^ (7 * i)) & 0xFF for enc_flag = bytes.fromhex("015c39473d046b1d771a327b590f07347d4979a38bae8283c9c384bfece298e9")."

chat session link - https://share.gemini.google/32F6IxH0vEiM

--- Output & Flag

Key: R3V3RS3M4NGO
Reward: Shaastra{k3y_g3n_m4k3s_m3_d1zzy}

## Flag

Final flag found - Shaastra{k3y_g3n_m4k3s_m3_d1zzy}
