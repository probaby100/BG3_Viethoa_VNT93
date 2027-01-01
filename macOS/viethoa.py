"""Install one VNT93 package in the Mac Public profile or remove our installation."""

import hashlib
import json
import os
import subprocess
import sys
import tempfile
import xml.etree.ElementTree as ET
from pathlib import Path

HERE = Path(__file__).resolve().parent
OUTPUT = HERE / "build"
SUPPORT = Path.home() / "Library/Application Support"
APP = SUPPORT / "Steam/steamapps/common/Baldurs Gate 3/Baldur's Gate 3.app"
DATA = APP / "Contents/Data"
PROFILE = Path.home() / "Documents/Larian Studios/Baldur's Gate 3"
SETTINGS = PROFILE / "PlayerProfiles/Public/modsettings.lsx"
MODS = PROFILE / "Mods"
RECORD = SUPPORT / "BG3-VNT93/install.json"
MODES = (
    ("100", "00e5f3e0-e0e6-498f-8f05-e5865cab4846"),
    ("50", "91829dc3-0a2e-4efb-a5ca-d5130ddc1e31"),
)


def digest(data):
    return hashlib.sha256(data).hexdigest()


def package(mode):
    name = f"VNT93_VI{mode}.pak"
    report = OUTPUT / "report.json"
    english = DATA / "Localization/English.pak"
    if not english.is_file():
        raise ValueError("Không tìm thấy game. Kiểm tra thư mục cài mặc định của Steam và chọn English.")
    game_hash = digest(english.read_bytes())
    info = json.loads(report.read_bytes()) if report.is_file() else {}
    if info.get("english_pak_sha256") != game_hash or not (OUTPUT / name).is_file():
        print("Đang chuẩn bị bản dịch. Vui lòng chờ…", flush=True)
        subprocess.run(["uv", "run", HERE / "build.py"], check=True, capture_output=True)
        info = json.loads(report.read_bytes())
    if game_hash != info["english_pak_sha256"]:
        raise ValueError("Gói Việt hóa không khớp với dữ liệu game trên máy.")
    data = (OUTPUT / name).read_bytes()
    if digest(data) != info["packages"][name]["sha256"]:
        raise ValueError("Bản dịch bị lỗi. Hãy giải nén lại bộ Việt hóa vào thư mục mới.")
    return data


def edit_settings(raw, mode):
    parser = ET.XMLParser(target=ET.TreeBuilder(insert_comments=True, insert_pis=True))
    root = ET.fromstring(raw, parser)
    mods = root.find("./region[@id='ModuleSettings']/node/children/node[@id='Mods']/children")
    if mods is None:
        raise ValueError("Không tìm thấy danh sách Mods trong modsettings.lsx.")
    ids = dict(MODES)
    changed = False
    for node in list(mods):
        uid = node.find("attribute[@id='UUID']")
        if uid is not None and uid.get("value", "").lower() in ids.values():
            mods.remove(node)
            changed = True
    if mode is None and not changed:
        return raw
    if mode:
        node = ET.SubElement(mods, "node", id="ModuleShortDesc")
        for key, kind, value in (
            ("Folder", "LSString", f"VNT93_VI{mode}"),
            ("MD5", "LSString", ""),
            ("Name", "LSString", f"VNT93 Việt {mode} (macOS)"),
            ("PublishHandle", "uint64", "0"),
            ("UUID", "guid", ids[mode]),
            ("Version64", "int64", "36028797018963968"),
        ):
            ET.SubElement(node, "attribute", id=key, type=kind, value=value)
    ET.indent(root, space="    ")
    return ET.tostring(root, encoding="utf-8", xml_declaration=True) + b"\n"


def replace(path, data):
    if data is None:
        path.unlink(missing_ok=True)
        return
    path.parent.mkdir(parents=True, exist_ok=True)
    with tempfile.NamedTemporaryFile(dir=path.parent, delete=False) as out:
        tmp = Path(out.name)
        try:
            out.write(data)
            out.flush()
            tmp.replace(path)
        finally:
            tmp.unlink(missing_ok=True)


def update(mode):
    if subprocess.call(["/usr/bin/pgrep", "-qx", "Baldur's Gate 3"]) == 0:
        raise ValueError("Hãy thoát hẳn Baldur’s Gate 3 trước khi đổi hoặc gỡ bản dịch.")
    state = json.loads(RECORD.read_bytes()) if RECORD.exists() else {}
    if not state and not mode:
        print("Không có bản Việt hóa nào do script này cài.")
        return
    if SETTINGS.is_symlink():
        raise ValueError("modsettings.lsx là liên kết, giữ nguyên để tránh thay nhầm tệp.")
    if mode and not SETTINGS.is_file():
        raise ValueError("Hãy mở game gốc đến menu chính rồi thoát để tạo hồ sơ Public.")

    # Only manage the package whose checksum we recorded during installation.
    changes = {}
    for label, _ in MODES:
        path = MODS / f"VNT93_VI{label}.pak"
        if path.is_symlink() or (
            path.exists()
            and (label != state.get("mode") or digest(path.read_bytes()) != state["pak_sha256"])
        ):
            raise ValueError(f"Tệp có sẵn hoặc đã bị sửa, giữ nguyên {path}")
        if label == mode:
            data = package(mode)
            changes[path] = data
        elif path.exists():
            changes[path] = None

    if SETTINGS.exists():
        current = SETTINGS.read_bytes()
        # Restore exact bytes when possible. Keep later changes to other mods.
        if digest(current) == state.get("settings_sha256"):
            original = state["original"].encode()
        else:
            original = edit_settings(current, None)
        changes[SETTINGS] = edit_settings(original, mode) if mode else original
    if mode:
        record = {
            "mode": mode,
            "pak_sha256": digest(data),
            "original": original.decode(),
            "settings_sha256": digest(changes[SETTINGS]),
        }
        changes[RECORD] = json.dumps(record, ensure_ascii=False, indent=2).encode()
    else:
        changes[RECORD] = None

    undo = {}
    try:
        for path, content in changes.items():
            previous = path.read_bytes() if path.exists() else None
            if previous != content:
                replace(path, content)
                undo[path] = previous
    except (OSError, KeyboardInterrupt):
        for path, previous in reversed(undo.items()):
            replace(path, previous)
        raise
    print(f"Đã cài gói Việt {mode}. Hãy kiểm tra menu sau khi nhấn PLAY." if mode else "Đã gỡ Việt hóa VNT93.")


def apply_mode(mode):
    try:
        update(mode)
    except subprocess.CalledProcessError:
        raise SystemExit(
            "Không tạo được gói Việt hóa. Hãy kiểm tra Internet và giải nén đầy đủ bộ Việt hóa."
        ) from None
    except (OSError, ValueError, KeyError, ET.ParseError) as exc:
        raise SystemExit(f"Không thể cập nhật Việt hóa. {exc}") from None


def ask_yes_no(question):
    while True:
        answer = input(f"{question} [Y/N] (Enter = Yes) → ").strip().lower()
        if answer in ("", "y", "yes"):
            return True
        if answer in ("n", "no"):
            return False
        print("Vui lòng nhập Y (Yes) hoặc N (No).")


def offer_close():
    if os.getenv("TERM_PROGRAM") != "Apple_Terminal" or not (
        sys.stdin.isatty() and sys.stdout.isatty()
    ):
        return
    try:
        if not ask_yes_no("Đóng cửa sổ Terminal này?"):
            return
    except (EOFError, KeyboardInterrupt):
        return

    # Launching the game can change the front window. Match our own terminal only.
    find_window = """on run argv
        set deviceName to item 1 of argv
        tell application "Terminal"
            repeat with w in windows
                if (count of tabs of w) is 1 then
                    set t to selected tab of w
                    if tty of t is deviceName and busy of t then return id of w
                end if
            end repeat
        end tell
    end run"""
    result = subprocess.run(
        ["/usr/bin/osascript", "-e", find_window, os.ttyname(sys.stdin.fileno())],
        check=False,
        capture_output=True,
        text=True,
    )
    window_id = result.stdout.strip()
    if result.returncode or not window_id.isdigit():
        print("Bạn có thể nhấn ⌘ + W để đóng tab này.")
        return

    # Let the .command and its shell finish before closing to avoid a termination prompt.
    close_when_idle = """on run argv
        set targetID to (item 1 of argv) as integer
        tell application "Terminal"
            repeat 50 times
                delay 0.1
                if not (exists window id targetID) then return
                set w to window id targetID
                if (count of tabs of w) is not 1 then return
                if not (busy of selected tab of w) then
                    close w
                    return
                end if
            end repeat
        end tell
    end run"""
    subprocess.Popen(
        ["/usr/bin/osascript", "-e", close_when_idle, window_id],
        stdin=subprocess.DEVNULL,
        stdout=subprocess.DEVNULL,
        stderr=subprocess.DEVNULL,
        start_new_session=True,
    )


def install():
    print("Baldur’s Gate 3 • Việt hóa VNT93")
    print("1. Việt 100 — Dịch cả tên phép, kỹ năng và trang bị.")
    print("2. Việt 50  — Giữ nhiều tên tiếng Anh để tiện tra cứu.")
    choice = input("Chọn 1 hoặc 2 (Enter = Việt 100, Q = thoát) → ").strip().lower()
    if choice == "q":
        raise SystemExit
    mode = {"": "100", "1": "100", "100": "100", "2": "50", "50": "50"}.get(choice)
    if not mode:
        raise SystemExit("Lựa chọn không hợp lệ. Chưa thay đổi gì.")
    launch = ask_yes_no("Mở game trực tiếp sau khi cài?")
    apply_mode(mode)
    if launch:
        status = subprocess.call(["/usr/bin/open", str(APP)])
        if status:
            raise SystemExit(status)


if __name__ == "__main__":
    if sys.argv[1:] == ["install"]:
        install()
    elif sys.argv[1:] == ["remove"]:
        apply_mode(None)
    else:
        raise SystemExit("Hãy chạy Chay-Viet-Hoa.command hoặc Go-Viet-Hoa.command.")
    offer_close()
