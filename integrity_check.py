import hashlib
import json
from pathlib import Path


def calc_hash(file_path: str) -> str:
    sha256_hash = hashlib.sha256()

    with open(file_path, "rb") as f:
        for chunk in iter(lambda: f.read(4096), b""): # Iter executa a função labmda até que o arquivo seja lido completamente
            sha256_hash.update(chunk)
    return sha256_hash.hexdigest()

def check_hash(file_path: str, expected_hash: str) -> bool:
    actual_hash = calc_hash(file_path)
    return actual_hash == expected_hash


def integrity_checker(file_path: str):
    path = Path(file_path)

    if path.is_dir():
        for file in path.iterdir():
            if file.is_file():
                file_hash = calc_hash(file)
                hashes_store(str(file), file_hash)

    if  path.is_file():
        file_hash = calc_hash(file_path)
        hashes_store(file_path, file_hash)
        

def hashes_store(file_path: str, file_hash: str):
    file_info = {file_path: file_hash}
    json_path = Path("hashes.json")

    if json_path.exists():
        with open(json_path, "r", encoding="utf-8") as f:
            data = json.load(f)
    else:
        data = []

    data.append(file_info)

    with open(json_path, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=4, ensure_ascii=False)

