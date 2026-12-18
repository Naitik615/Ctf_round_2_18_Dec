# Challenge 8 — Judgment Day

## Question

We're hiring, and this resume landed in our inbox. The candidate is a little too proud of a project he says he can't talk about. Before we call him in, find out what he's actually been building.
Flag format: Shaastra{...}

## How did I solved it

--- Files found
resume.pdf (fictional engineer resume for Dave Synthmort)

--- What was wrong

    Reading resume.pdf gave a few key clues:
    - Name: Dave Synthmort
    - Date of birth: 29 August 1997
    - Secret project: TECHCOM ("Backend lead for Project TECHCOM (internal, unreleased)")
    - GitHub: https://github.com/Dave-Synthmort

    Checking Dave's GitHub repositories showed a repo called "genesis" (not mentioned on the resume). Its commit history confirmed TECHCOM was renamed to Genesis, and commit b10cdca added genesis/vault.py with an unseal() function that takes a DDMMYYYY date key ("Same one as always") -> 29081997 (29 August 1997, also matching DAY_ZERO in genesis/config.py).

    The encrypted TECHCOM_RELEASE_KEY was supposed to be in a .env file, which wasn't on main. Checking GitHub events revealed a deleted branch (local-config) with a closed Pull Request (#1). Fetching refs/pull/1/head showed a commit named "oops" (55a22ca) that had deleted .env, and the previous commit (7932ddb) still had the full .env file with the sealed key.

-- How It Was Solved

    Fetched the closed PR commit history and recovered .env from commit 7932ddb:
    git clone https://github.com/Dave-Synthmort/genesis.git
    git fetch origin refs/pull/1/head
    git show 7932ddb:.env

    Then decrypted TECHCOM_RELEASE_KEY using genesis/vault.py and the date key 29081997:
    python3 genesis/vault.py 29081997 "sealed:1997082902140000d2a6c0de008849eae297b2ef60329a83ba6c300ea10642924b01e9c36f2d7d0376257c897b13a44d203382ae2da68c471d65bdee1e"

chat session link - 

--- Output & Flag

Shaastra{end.of.the.world.secret}

## Flag

Final flag found - Shaastra{end.of.the.world.secret}
