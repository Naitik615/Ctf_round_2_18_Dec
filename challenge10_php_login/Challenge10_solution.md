# Challenge 10 — Php Login

## Question

SHAASTRA LEGACY VAULT — Authentication Node v0.9.4. The system status banner brags that encryption is MD5. Maybe that's not just a joke.

http://34.100.195.217:8084

Flag format: Shaastra{...}

## How did I solved it

--- Files found
None — this is a live web challenge at http://34.100.195.217:8084.

--- What was wrong

    The login page hashes the submitted password with MD5 and compares it using PHP's loose comparison (`==`) against a stored "magic hash" (an MD5 hash starting with `0e` followed only by digits, which PHP treats as `0` in scientific notation).

    Because `md5("240610708") = "0e462097431906509019562988736854"`, PHP evaluates `"0e462097431906509019562988736854" == "0e..."` as `0 == 0` -> True, granting access without knowing the real password.

-- How It Was Solved

    No script was needed—just sending a POST request (or typing `240610708` into the password box):
    curl -s -X POST -d "password=240610708" http://34.100.195.217:8084

--- Output & Flag

Access Granted! Welcome back. Flag: Shaastra{w0w_u_g03_y03r_a45w3r}

## Flag

Final flag found - Shaastra{w0w_u_g03_y03r_a45w3r}
