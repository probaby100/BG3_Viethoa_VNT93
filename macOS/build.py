# /// script
# requires-python = ">=3.10"
# dependencies = ["bg3forge==0.2.0", "lz4==4.4.5"]
# ///
"""Build local BG3 translation mods. Never install them or edit the game."""

import hashlib
import json
import plistlib
import re
import struct
import zlib
from pathlib import Path
from tempfile import TemporaryDirectory

from bg3forge.pak import PakEntry, PakHeader, PakReader
from bg3forge.parsers import (
    LocaEntry,
    ModuleInfo,
    build_meta_document,
    parse_loca,
    write_loca,
    write_lsx,
)
from lz4.block import compress
from viethoa import DATA, HERE, MODES, OUTPUT

SOURCE = HERE.parent / "Thư mục Việt Hóa/bin/BG3VietHoa"
LOCALE = "Localization/English/"
# BG3VH stores the eight non-default speaker/listener pairs once per mode.
GENDER = (
    "english_to_F.loca",
    "english_M_to_X.loca",
    "Gender/Female/english.loca",
    "Gender/Female/english_to_F.loca",
    "Gender/Female/english_F_to_X.loca",
    "Gender/Neutral/english_X_to_M.loca",
    "Gender/Neutral/english_X_to_F.loca",
    "Gender/Neutral/english_X_to_X.loca",
)
TOKENS = re.compile(
    r"</?[A-Za-z]+\b[^>]*>|\[\d+\]|\{\d+\}|%[sd]|"
    r"\[(?:[^\]\n]+_)?[0-9a-f]{8}(?:-[0-9a-f]{4}){3}-[0-9a-f]{12}\]"
)


def uid_key(uid):
    """BG3VH v1 uses MurmurHash3 x64 with two distinct initial values."""
    mask = (1 << 64) - 1

    def rotate(x, bits):
        x &= mask
        return ((x << bits) | (x >> (64 - bits))) & mask

    def mix(x):
        x = ((x ^ (x >> 33)) * 0xFF51AFD7ED558CCD) & mask
        x = ((x ^ (x >> 33)) * 0xC4CEB9FE1A85EC53) & mask
        return x ^ (x >> 33)

    raw = uid.encode("utf-8")
    h1, h2 = 0x9E3779B97F4A7C15, 0x55C5E55DFB685F30
    c1, c2 = 0x87C37B91114253D5, 0x4CF5AD432745937F
    for i in range(0, len(raw), 16):
        block = raw[i : i + 16]
        x, y = struct.unpack("<QQ", block.ljust(16, b"\0"))
        h1 ^= (rotate(x * c1, 31) * c2) & mask
        if len(block) == 16:
            h1 = ((rotate(h1, 27) + h2) * 5 + 0x52DCE729) & mask
        h2 ^= (rotate(y * c2, 33) * c1) & mask
        if len(block) == 16:
            h2 = ((rotate(h2, 31) + h1) * 5 + 0x38495AB5) & mask
    h1 = ((h1 ^ len(raw)) + (h2 ^ len(raw))) & mask
    h2 = ((h2 ^ len(raw)) + h1) & mask
    h1, h2 = mix(h1), mix(h2)
    h1 = (h1 + h2) & mask
    return struct.pack("<QQ", h1, (h2 + h1) & mask)


def read_bg3vh(data):
    if len(data) < 64 or data[:8] != b"BG3VH\0\1\0":
        raise ValueError("Cần gói BG3VH phiên bản 1")
    count, buckets, groups, strings, base, rows, gender, pool, size, crc = struct.unpack_from(
        "<9I4xI", data, 8
    )
    if (
        base != 64
        or rows != base + buckets * 4
        or gender != rows + count * 28
        or pool != gender + groups * 64
        or pool + size != len(data)
    ):
        raise ValueError("Sai kích thước bảng BG3VH")
    if zlib.crc32(memoryview(data)[base:]) != crc:
        raise ValueError("Sai CRC32 của BG3VH")

    texts = {}
    pos = pool
    while pos < len(data):
        (length,) = struct.unpack_from("<I", data, pos)
        end = pos + 4 + length
        if not length or data[end : end + 1] != b"\0":
            raise ValueError(f"Chuỗi BG3VH không hợp lệ ở byte {pos}")
        texts[pos - pool] = data[pos + 4 : end].decode("utf-8")
        pos = (end + 4) & ~3
    if len(texts) != strings or pos != len(data):
        raise ValueError("Sai số chuỗi trong BG3VH")

    variants = [
        tuple(None if off == 0xFFFFFFFF else texts[off] for off in offsets)
        for offsets in struct.iter_unpack("<16I", data[gender:pool])
    ]
    translations = {}
    for key, full, half, group in struct.iter_unpack("<16sIIH2x", data[rows:gender]):
        if key in translations or (group != 0xFFFF and group >= groups):
            raise ValueError(f"Mã trùng hoặc nhóm không hợp lệ trong BG3VH tại {key.hex()}")
        translations[key] = (texts[full], texts[half]), () if group == 0xFFFF else variants[group]
    return translations


def translated(entry, text):
    if (
        not text
        or "\0" in text
        or sorted(TOKENS.findall(entry.text)) != sorted(TOKENS.findall(text))
    ):
        raise ValueError(f"Sai văn bản, thẻ hoặc biến số tại {entry.key}")
    return LocaEntry(entry.key, entry.version, text)


def localize(rows, mode):
    tables = {name: [] for name in ("english.loca", *GENDER)}
    start = mode * len(GENDER)
    for entry, values in rows:
        # A full override must also keep the Mac strings missing from VNT93.
        if values is None:
            tables["english.loca"].append(entry)
            continue
        texts, variants = values
        tables["english.loca"].append(translated(entry, texts[mode]))
        for name, text in zip(GENDER, variants[start : start + len(GENDER)]):
            if text is not None:
                tables[name].append(translated(entry, text))
    return tables


def gui_files():
    # Game.pak uses .DDS even where the Windows VFS has .dds.
    with PakReader(DATA / "Game.pak") as pak:
        names = {name.casefold(): name for name in pak.names()}
    root = SOURCE / "vfs"
    files = {}
    for path in sorted((root / "Public/Game/GUI").rglob("*")):
        if path.suffix.lower() not in {".ttf", ".xaml", ".lsx", ".dds"}:
            continue
        name = path.relative_to(root).as_posix()
        if name.casefold() not in names:
            raise ValueError(f"Không tìm thấy {name} trong Game.pak")
        files[names[name.casefold()]] = path.read_bytes()
    if len(files) != 29:
        raise ValueError("Cần đủ 21 phông, 5 tệp giao diện và 3 ảnh tải của VNT93")
    return files


def write_pak(path, files):
    # Match the Mac v18 archives: 40-byte header, then 64-byte aligned payloads.
    index = bytearray()
    with path.open("wb") as out:
        out.write(bytes(40))
        for name, raw in files.items():
            blob = compress(raw, mode="high_compression", store_size=False)
            index.extend(PakEntry(name, out.tell(), 0, 0x42, len(blob), len(raw)).pack())
            out.write(blob)
            out.write(b"\xad" * (-len(blob) % 64))
        offset = out.tell()
        table = compress(bytes(index), store_size=False)
        out.write(struct.pack("<II", len(files), len(table)))
        out.write(table)
        out.seek(0)
        out.write(PakHeader(18, offset, 8 + len(table), 0, 30, bytes(16), 1).pack())


def verify_pak(path, files, tables, prefix):
    with PakReader(path) as pak:
        if sorted(pak.names()) != sorted(files):
            raise ValueError(f"Sai danh sách tệp trong {path.name}")
        for name, expected in files.items():
            raw = pak.read(name)
            if raw != expected:
                raise ValueError(f"Sai dữ liệu trong {name}")
            if name.startswith(prefix) and parse_loca(raw) != tables[name.removeprefix(prefix)]:
                raise ValueError(f"Sai UID, phiên bản hoặc văn bản trong {name}")


def build():
    source = (SOURCE / "bg3_viethoa.bg3vh").read_bytes()
    translations = read_bg3vh(source)
    with (DATA.parent / "Info.plist").open("rb") as info:
        version = plistlib.load(info)["CFBundleShortVersionString"]
    english_pak = DATA / "Localization/English.pak"
    with PakReader(english_pak) as pak:
        english = parse_loca(pak.read(LOCALE + "english.loca"))
    if len({e.key for e in english}) != len(english):
        raise ValueError("Có UID trùng trong English.pak")
    rows = []
    missing = []
    for entry in english:
        values = translations.pop(uid_key(entry.key), None)
        rows.append((entry, values))
        if values is None:
            missing.append(entry.key)
    matched = len(rows) - len(missing)
    if matched == 0:
        raise ValueError("Không có mã nào khớp với bản game")

    gui = gui_files()
    report = {
        "game_version": version,
        "english_pak_sha256": hashlib.sha256(english_pak.read_bytes()).hexdigest(),
        "bg3vh_sha256": hashlib.sha256(source).hexdigest(),
        "english_entries": len(english),
        "matched": matched,
        "fallback_count": len(missing),
        "unused_bg3vh_keys": sorted(k.hex() for k in translations),
        "gender_groups": sum(bool(values[1]) for _, values in rows if values),
        "packages": {},
        "fallback_uids": missing,
    }
    if OUTPUT.is_symlink():
        raise ValueError("Thư mục build không được là liên kết tượng trưng")
    OUTPUT.mkdir(exist_ok=True)
    with TemporaryDirectory(dir=OUTPUT) as staging:
        for mode, (label, uuid) in enumerate(MODES):
            folder = f"VNT93_VI{label}"
            module = ModuleInfo(f"VNT93 Việt {label} (macOS)", uuid, folder, author="VNT93")
            tables = localize(rows, mode)
            files = {f"Mods/{folder}/meta.lsx": write_lsx(build_meta_document(module)).encode()}
            for name, entries in tables.items():
                files[LOCALE + name] = write_loca(entries)
            files.update(gui)
            path = Path(staging) / f"{folder}.pak"
            write_pak(path, files)
            verify_pak(path, files, tables, LOCALE)
            variants = sum(len(tables[name]) for name in GENDER)
            report["packages"][path.name] = {
                "sha256": hashlib.sha256(path.read_bytes()).hexdigest(),
                "files": len(files),
                "changed_texts": sum(en.text != vi.text for en, vi in zip(english, tables["english.loca"])),
                "gender_variants": variants,
                "tables": {name: len(entries) for name, entries in tables.items()},
            }
            print(f"{path.name} — {matched} mã khớp, {variants} biến thể")
        (Path(staging) / "report.json").write_text(json.dumps(report, indent=2) + "\n", "utf-8")
        for path in Path(staging).iterdir():
            path.replace(OUTPUT / path.name)
    print(f"Giữ tiếng Anh cho {len(missing)} mã. Kết quả tại {OUTPUT}")


if __name__ == "__main__":
    build()
