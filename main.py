import os

ENTRY = "I waited 3 hours in a queue for a ride that lasted 90 seconds, and the guide still called it 'the happiest place on Earth'. One star; the happiest place charges extra for shade."


# Menulis entri ke $MAKEFUN_OUTPUT_DIR/entry.txt (default /output/entry.txt).
# Entri dijaga dalam gate 1-250 karakter dan maks 2 kalimat (177 karakter, 2 kalimat).
def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    try:
        os.chmod(path, 0o644)
    except OSError:
        pass


if __name__ == "__main__":
    main()
