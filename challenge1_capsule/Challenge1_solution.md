# Challenge 1 — Capsule

## Question

Arjun built a time-capsule app that needs no password: "the key is the moment you seal it". He sealed a message for his future self and left a note on his desk. Open it ten years early.

Flag format: Shaastra{...} (case-sensitive)

## How did I solved it

--- Files found
capsule.py ,note.txt ,capsule.bin

--- What was wrong

    Arjun's app claims you don't need a password because "the key is the moment you seal it." Looking at capsule.py, it takes the exact time in milliseconds when the file was sealed, hashes it, and uses that as the encryption key.

    Normally, guessing a timestamp would be hard—except note.txt tells almost the exact time:

        "28 Nov 2026, the clock on my phone said 11:47 PM... - Arjun, Chennai"

    Because the date, hour, minute, and timezone (Chennai = IST, UTC+05:30), the only unknown part is the seconds and milliseconds within that single minute. One minute only has 60,000 milliseconds, which is tiny for a computer to test.

-- How It Was Solved (AI-Assisted Script)

I asked AI to write a Python script that loops through all 60,000 possible milliseconds in 11:47 PM (Chennai time), generates the key for each one just like capsule.py does, and tries to unlock capsule.bin until readable English text appears.
(capsule.py)


chat session used -- https://share.gemini.google/6PTkATTp1bGE

--- Output & Flag

Running the script found the exact sealing time (1795889870721, i.e., 23:47:50.721 IST) in under a second and printed:

text
Dear future me,
if you are reading this, the capsule worked. the code to claim the prize is
Shaastra{time.is.not.a.secret.key.2b9f}


## Flag

Final flag found - Shaastra{time.is.not.a.secret.key.2b9f}
