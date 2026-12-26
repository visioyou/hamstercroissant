import os
import tempfile


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, "entry.png")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    dst = os.path.join(out_dir, "entry.png")

    # gambarnya harus di bawah 1MB, kalau lebih mending gagal di sini
    if os.path.getsize(src) > 1048576:
        raise ValueError("entry.png lebih dari 1MB")

    with open(src, "rb") as f:
        data = f.read()

    # tulis ke file temp dulu, baru replace, biar outputnya utuh
    fd, tmp = tempfile.mkstemp(dir=out_dir, suffix=".tmp")
    try:
        with os.fdopen(fd, "wb") as f:
            f.write(data)
            f.flush()
            os.fsync(f.fileno())
        os.chmod(tmp, 0o644)
        os.replace(tmp, dst)
    except BaseException:
        try:
            os.unlink(tmp)
        except OSError:
            pass
        raise


if __name__ == "__main__":
    main()
