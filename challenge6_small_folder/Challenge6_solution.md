# Challenge 6 — Small Folder

## Question

Can you navigate the twists and turns of the file and find the flag?
Download the attached repository and dig through its history. git log shows more commits than the latest file content lets on — and there's more than one branch.
Flag format: Shaastra{...}

## How did I solved it

--- Files found
gitquestion/ (a git repository containing msg.txt and a .git folder)

--- What was wrong

    If you just open msg.txt directly, it only shows a normal welcome message:
    "Hello Participant! Welcome to Shaastra CTF 2025!! We are glad you are here. Keep searching for the flag! All the Best :)"

    The flag isn't in the latest file—it was split into 3 parts and hidden across old commits and another branch in the git history:

    1. Part 1 (seventh commit on master): Someone added "Here is the flag for you: Shaastra{m@" to msg.txt, and then deleted it in the eighth commit.
    2. Part 2 (fourth commit on master): That commit added a hint: "This Commit helps you find 2nd part of flag", and the commit's Author name itself was "ster_!n".
    3. Part 3 (side branch): Checking the other branch named "side" shows a separate file called flag.txt containing: "And here is the last part: _g1t_commit}".

-- How It Was Solved

    No Python script was needed here—just checking all branches and commit diffs using git:
    git log --all --oneline --decorate --graph
    git log --all -p

    Joining the three parts together:
    Shaastra{m@  +  ster_!n  +  _g1t_commit}

--- Output & Flag

commit 9033644 (seventh commit): +Here is the flag for you: Shaastra{m@
commit 5f1fc36 (fourth commit): Author: ster_!n <ster--n@gitworld.example>
commit f1d52f5 (side branch, flag.txt): And here is the last part: _g1t_commit}

## Flag

Final flag found - Shaastra{m@ster_!n_g1t_commit}
