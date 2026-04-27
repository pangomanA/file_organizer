from pathlib import Path

FILES = {
    "c_cpp_files": [".c", ".cpp"],
    "python_files": [".py"],
    "rust_files": [".rs"],
    "documents": [".txt", ".pdf"],
}


def main():

    raw_path: str = "~/file_test"
    target: Path = Path(raw_path).expanduser()

    if not target.exists():
        print("directory not found")
        return

    for file in target.iterdir():
        if not file.is_file():
            continue
        found = False
        for direcotory, extentions in FILES.items():
            if file.suffix in extentions:
                new_path = target / direcotory
                new_path.mkdir(exist_ok=True)  # if directory handle error

                file.rename(new_path / file.name)
                found = True
                break

        if not found:
            other = target / "others"
            other.mkdir(exist_ok=True)
            file.rename(other / file.name)


if __name__ == "__main__":
    main()  # calling the main func
