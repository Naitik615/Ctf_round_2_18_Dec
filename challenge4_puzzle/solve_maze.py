import socket
import time

HOST = "34.100.195.217"
PORT = 5002

# (dx, dy, move_cmd, reverse_cmd)
DIRS = [
    (0, 1, "w", "s"),
    (0, -1, "s", "w"),
    (-1, 0, "a", "d"),
    (1, 0, "d", "a"),
]

# State tracking across reconnects
walls = set()
traps = set()
visited = set([(0, 0)])
path = []  # List of move commands from (0, 0) to current position
pos = (0, 0)


def recv_until_prompt(sock, timeout=2.0):
    sock.settimeout(timeout)
    data = b""
    try:
        while True:
            chunk = sock.recv(4096)
            if not chunk:
                break
            data += chunk
            # Heuristic: stop once we see a known response or prompt ending
            text = data.decode(errors="ignore")
            if any(
                k in text
                for k in (
                    "Blocked by a wall.",
                    "Moved.",
                    "You're trapped!",
                    "Shaastra{",
                    "}",
                )
            ):
                # Give a tiny window in case the flag or prompt spans a second packet
                sock.settimeout(0.2)
    except socket.timeout:
        pass
    return data.decode(errors="ignore")


def connect():
    s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    s.connect((HOST, PORT))
    banner = recv_until_prompt(s, timeout=1.5)
    print(f"[+] Connected. Banner:\n{banner.strip()}")
    return s


def replay_path(sock, moves):
    for cmd in moves:
        sock.sendall((cmd + "\n").encode())
        resp = recv_until_prompt(sock)
        if "Moved." not in resp:
            print(f"[!] Unexpected response during replay on '{cmd}': {resp.strip()}")
            return False, resp
    return True, ""


def solve():
    global pos
    sock = connect()

    # Use an explicit DFS stack: each entry is (cell_x, cell_y, next_dir_index)
    # Wait: recursive-style backtracking via stack matches path replay cleanly
    def dfs():
        global pos, sock
        x, y = pos

        for dx, dy, cmd, rev in DIRS:
            nx, ny = x + dx, y + dy
            if (nx, ny) in walls or (nx, ny) in traps or (nx, ny) in visited:
                continue

            sock.sendall((cmd + "\n").encode())
            resp = recv_until_prompt(sock)

            if "Blocked by a wall." in resp:
                walls.add((nx, ny))
                continue

            if "You're trapped!" in resp:
                print(f"[!] Trap at ({nx}, {ny}). Reconnecting and replaying {len(path)} moves...")
                traps.add((nx, ny))
                sock.close()
                time.sleep(0.1)
                sock = connect()
                ok, err = replay_path(sock, path)
                if not ok:
                    raise RuntimeError(f"Failed to replay path: {err}")
                continue

            if "Moved." in resp:
                visited.add((nx, ny))
                path.append(cmd)
                pos = (nx, ny)
                print(f"[*] Moved {cmd} -> {pos} (visited={len(visited)}, walls={len(walls)}, traps={len(traps)})")

                if dfs():
                    return True

                # Backtrack
                sock.sendall((rev + "\n").encode())
                back_resp = recv_until_prompt(sock)
                if "Moved." not in back_resp:
                    # Handle unexpected flag or disconnect on backtrack
                    print(f"[!] Unexpected response on backtrack '{rev}': {back_resp.strip()}")
                    if "Shaastra{" in back_resp:
                        return True
                    raise RuntimeError(f"Backtrack failed: {back_resp}")
                path.pop()
                pos = (x, y)
                continue

            # Anything else is likely the flag (or a server error)
            print(f"\n[FLAG / OTHER RESPONSE at ({nx}, {ny})]:\n{resp}")
            return True

        return False

    try:
        found = dfs()
        if not found:
            print("[-] DFS exhausted all reachable cells without finding the flag.")
    finally:
        try:
            sock.close()
        except Exception:
            pass


if __name__ == "__main__":
    solve()