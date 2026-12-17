# py04 – Data Archivist 📜

Working with files: reading, writing, the three standard streams, and `with`.

**Test file:** create `ancient_fragment.txt` with a few lines, then run
`python3 ex0/ft_ancient_text.py ancient_fragment.txt`.

---

### ex0 – `ft_ancient_text.py`
**Learns:** opening a file, reading it, and always closing it.
```python
try:
    file = open(name)
except OSError as error:           # missing file, no permission...
    print(f"Error opening file '{name}': {error}")
try:
    content = file.read()
finally:
    file.close()
```
**Explain:** `open()` returns a file object (`TextIOWrapper`), not the text itself.

### ex1 – `ft_archive_creation.py`
**Learns:** changing data and writing it to a new file.
```python
result += line + "#\n"              # add '#' to every line
file = open(name, "w")              # "w" creates or replaces the file
file.write(content)
```

### ex2 – `ft_stream_management.py`
**Learns:** the three streams: `stdin` (input), `stdout` (normal output), `stderr` (errors).
```python
sys.stderr.write(f"[STDERR] {message}\n")   # errors go to stderr
name = sys.stdin.readline().strip()          # input without input()
```
**Explain:** run with `2>/dev/null` and the error lines disappear, proving they use a different stream.

### ex3 – `ft_vault_security.py`
**Learns:** `with` closes the file automatically, even if an error happens.
```python
with open(name, "w") as file:
    file.write(content)
return (True, "Content successfully written to file")
```
**Explain:** the function always returns `(success, text)` instead of crashing.
