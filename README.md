# Module 04 — Data Archivist: Digital Preservation in the Cyber Archives

**Theme:** 2087 Cyber Archives — recovering, preserving, and securely managing "data fragment" files.
**Core topics:** file I/O (`open`/`read`/`write`/`close`), the three standard streams (stdin/stdout/stderr), context managers (`with`).

**Important restriction for this module:** the `with` statement is explicitly forbidden until Exercise 3 — Ex0/Ex1/Ex2 must open and close files manually.

---

## Ex0 — Ancient Text Recovery (open/read/close, error handling)

Reads a filename from `sys.argv`, opens and displays it like `cat` would.

- `open(name)` returns a **file object** (`_io.TextIOWrapper`), not a string — the text itself only appears after calling `.read()` on that object. Printing the file object directly shows something like `<_io.TextIOWrapper name='...' mode='r' encoding='UTF-8'>`.
- `open()` can fail with `OSError` (or its subclasses `FileNotFoundError`, `PermissionError`) — catch `OSError` broadly to cover both "doesn't exist" and "no permission" in one block; the exception's string form (via an f-string) already contains the exact system message (`[Errno 2] No such file or directory: '...'`).
- Must call `.close()` explicitly at the end (no `with` allowed yet) — forgetting it, or calling it on the wrong object (e.g. on the string returned by `.read()` instead of on the file object itself), are the classic early mistakes.
- No arguments given → print usage and stop, without attempting to open anything.

---

## Ex1 — Archive Creation (write, transform)

Extends Ex0: after reading and closing the source file, appends a `#` to the end of every line, then optionally saves the result to a new file.

- Transform: `content.split("\n")` → list of lines; watch out for a trailing empty string if the source file ends in a newline (very common) — filtering it out (`if line != ""`) avoids an extra stray `#` on its own line. Rejoin with `"\n".join(lines)`.
- Writing: `open(filename, "w")` — the `"w"` mode both creates a new file and **silently overwrites** an existing one (no warning). Testing by accidentally saving over the *source* file corrupts it for subsequent runs — always use a distinct destination name while testing.
- `input()` allowed here (still is in Ex1, gets swapped out in Ex2) to ask for the destination filename; empty input means "don't save".

---

## Ex2 — Stream Management (stdout/stderr, stdin without `input()`)

Same program as Ex1, but error messages move to a separate channel and input is read manually.

- **stdout** vs **stderr**: two logically separate output channels (usually both land in the same terminal, but can be redirected independently, e.g. `prog 2> errors.log`). `print()` writes to stdout by default; error messages must go to `sys.stderr.write(...)` instead, with an explicit `[STDERR]` prefix.
- `.write()` differs from `print()`: takes exactly one string argument (build it with an f-string first), and does **not** add a trailing newline automatically — must include `\n` manually.
- Reading without `input()`: `sys.stdin.readline()` blocks and waits for a line of typed input just like `input()` did, but the returned string **includes** the trailing `\n` — strip it with `.strip()`.
- **Buffering gotcha**: printing a prompt with `print(msg, end="")` (no newline) may not actually appear on screen before the program blocks waiting on `sys.stdin.readline()`, because stdout can be buffered. Fix: call `sys.stdout.flush()` right after the prompt print, forcing it out immediately.
- The write-target file can *also* fail to open (e.g. no permission) — needs its own separate `try/except OSError`, nested inside the "user gave a non-empty filename" branch, distinct from the outer one guarding the original read.

---

## Ex3 — Vault Security (the `with` statement / context managers)

Introduces `with` — finally allowed here, and required.

- Manual pattern used until now (`open()` ... `close()`) leaves the file open if an exception happens *between* those two calls — a resource leak. `with open(...) as f: ...` guarantees `.close()` runs automatically the moment the block ends, **even if an exception was raised inside it**.
- Built `secure_archive(file_name, file_mode="read", file_contain="")`, a single function providing safe read/write access:
  - Always returns a `tuple[bool, str]` — success flag plus either the file's content (read) / a fixed confirmation message (write) / an error message (failure). Never raises — failures are reported through the returned tuple instead.
  - Read branch: `with open(file_name) as f: content = f.read(); return (True, content)`, wrapped in `try/except OSError as e: return (False, str(e))`.
  - Write branch: `with open(file_name, "w") as f: f.write(file_contain)`, then `return (True, "Content successfully written to file")` — that confirmation string is fixed text, not derived from the file object.
  - Both branches need their own `try/except OSError`, since either can independently fail to open (missing file for read, permission denied for write).
- To *prove* `with` really closes the file (useful for the oral defense): check `f.closed` right after the `with` block ends (`True`), or force an exception inside the block on purpose and confirm `f.closed` is still `True` afterward — demonstrates the guarantee holds even on abnormal exit.

---

## Recurring gotchas across the module

- `open()` gives you a *handle*, not the text — always go through `.read()` to get the string content.
- `"w"` mode is destructive and silent — never point it at a file you still need.
- Distinguish "the file I'm reading" from "the file I'm about to write" when building error messages — easy to accidentally reuse the wrong filename variable in a nested `except`.
- Platform quirks: `/etc/master.passwd` (used in the PDF's examples) is macOS/BSD-specific — on Linux it simply doesn't exist, so testing "permission denied" there requires a different target file (e.g. `/etc/shadow`), and even then WSL-on-Windows filesystems (`/mnt/c/...`) may not enforce Unix permissions strictly.
- `with` doesn't remove the need for exception handling — it only guarantees cleanup (`.close()`); you still need `try/except` around the `with` block to catch failures like the file not existing in the first place.