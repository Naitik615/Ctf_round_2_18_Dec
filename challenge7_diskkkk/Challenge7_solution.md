# Challenge 7 — Diskkkk

## Question

We found a disk while surfing through the internet. Analyze it.
Flag format: Shaastra{...}

## How did I solved it

--- Files found
diskkkk.img (a 100 MB Linux ext4 disk image inside diskkkk.zip)

Extracting the disk image with 7z (7z x diskkkk.img) gave several folders:
- Desktop/: a.out, adder.exe, notasecret.sh
- Documents/: funnyspeech.txt, my diary.txt, oishimono ga tabetayi.txt
- Music/: Mzg1ODMxNTIzMzg1ODM3_JzthsfvUY24.MP3
- Pictures/: flag, window.png

--- What was wrong

    Most of the files on the disk (the text files, notasecret.sh, a.out, adder.exe, and the MP3) are decoys. The actual flag is split into two parts inside the Pictures/ folder:

    1. Pictures/window.png: Even though it's named .png, it is actually an HEIC photo of a window. At the very end of the file, there is a hidden Base64 string:
       Vm14U1MySXlSa2RpUm14VllXdEtjVmxzVmxwTk1WcHlXa2MxYUZJd01UUlVNR2h2WVcxU05rMUVhejA9
       Decoding this string from Base64 5 times in a row gives the first half of the flag:
       Shaastra{Th!s_1s

    2. Pictures/flag: This file has no extension, but it is also an HEIC image. Converting it to PNG (using ffmpeg) and opening it shows handwritten text on paper:
       _the_fl@g}

-- How It Was Solved (AI-Assisted Script)

    I extracted the disk image with 7z, converted Pictures/flag to PNG to read the handwritten second half, and asked AI to write a short Python script to repeatedly decode the Base64 string found at the end of Pictures/window.png:
    (decode.py)

    "Write a Python script to read the tail of window.png, extract the Base64 string, and decode it repeatedly until it prints readable text."

chat session link - 

--- Output & Flag

1 b'VmxSS2IyRkdiRmxVYWtKcVlsVlpNMVpyWkc1aFIwMTRUMGhvYW1SNk1Eaz0='
2 b'VlRKb2FGbFlUakJqYlVZM1ZrZG5hR014T0hoamR6MDk='
3 b'VTJoaFlYTjBjbUY3VkdnaGMxOHhjdz09'
4 b'U2hhYXN0cmF7VGghc18xcw=='
5 b'Shaastra{Th!s_1s'

Combined with "_the_fl@g}" from Pictures/flag:
Shaastra{Th!s_1s_the_fl@g}

## Flag

Final flag found - Shaastra{Th!s_1s_the_fl@g}
