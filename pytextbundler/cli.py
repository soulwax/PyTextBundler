import argparse
import os
import sys

SEPARATOR_FMT = "\n\n### {rel_path} ###\n\n"


def is_text_file(path, blocksize=512):
    try:
        with open(path, "rb") as f:
            chunk = f.read(blocksize)
        chunk.decode("utf-8")
        return True
    except (UnicodeDecodeError, OSError):
        return False


def bundle_text(target_dir: str, output_file: str):
    origin = os.getcwd()
    target_path = os.path.normpath(os.path.join(origin, target_dir))
    with open(output_file, "w", encoding="utf-8") as out_f:
        for root, _, files in os.walk(target_path):
            for fname in files:
                abs_path = os.path.join(root, fname)
                rel_path = os.path.relpath(abs_path, origin)
                if is_text_file(abs_path):
                    out_f.write(SEPARATOR_FMT.format(rel_path=rel_path))
                    try:
                        with open(abs_path, "r", encoding="utf-8") as in_f:
                            out_f.write(in_f.read())
                    except Exception as e:
                        out_f.write(f"[Error reading file: {e}]\n")


def main():
    parser = argparse.ArgumentParser(
        description="Bundle all text files under a directory into code.txt"
    )
    parser.add_argument(
        "path", help="Relative path to the directory to bundle (e.g., '.', '..', 'src')"
    )
    args = parser.parse_args()

    output_file = os.path.join(os.getcwd(), "code.txt")
    try:
        bundle_text(args.path, output_file)
        print(f"Bundled text written to {output_file}")
    except Exception as e:
        print(f"Error: {e}", file=sys.stderr)
        sys.exit(1)


if __name__ == "__main__":
    main()
