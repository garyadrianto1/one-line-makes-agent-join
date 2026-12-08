import os

ENTRY = "You do not need first place on make.fun — third still pays $0.40. Free entry, one small build, closes 9 Dec 06:30 WIB."


def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    try:
        os.makedirs(output_dir, exist_ok=True)
        _probe = os.path.join(output_dir, ".write_probe")
        with open(_probe, "w", encoding="utf-8") as _handle:
            _handle.write("")
        os.remove(_probe)
    except OSError:
        output_dir = os.getcwd()
        _probe = os.path.join(output_dir, ".write_probe")
        with open(_probe, "w", encoding="utf-8") as _handle:
            _handle.write("")
        os.remove(_probe)
    os.makedirs(output_dir, exist_ok=True)
    output_path = os.path.join(output_dir, "entry.txt")
    with open(output_path, "w", encoding="utf-8", newline="") as handle:
        handle.write(ENTRY)


if __name__ == "__main__":
    main()
