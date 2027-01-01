#!/bin/zsh -f
set -eu

fail() {
    print -u2 -- "$1"
    exit 1
}

# Keep the runtime private to this user. Avoid the Xcode stub at /usr/bin/python3.
runtime="$HOME/Library/Application Support/BG3-VNT93/runtime"
version=0.11.6
case "$(/usr/bin/uname -m)" in
    arm64)
        arch=aarch64
        checksum=4b69a4e366ec38cd5f305707de95e12951181c448679a00dce2a78868dfc9f5b ;;
    x86_64)
        arch=x86_64
        checksum=8e0ed5035eaa28c7c8cd2a46b5b9a05bfff1ef01dbdc090a010eb8fdf193a457 ;;
    *) fail "Bộ cài chỉ hỗ trợ máy Mac dùng chip Apple hoặc Intel." ;;
esac

bin="$runtime/uv-$version-$arch"
export PATH="$bin:$HOME/.local/bin:$PATH"
if [[ ! -d "$runtime/python" ]]; then
    print "Đang chuẩn bị cho lần đầu. Vui lòng chờ…"
fi
if ! command -v uv >/dev/null; then
    /bin/mkdir -p "$bin"
    tmp=$(/usr/bin/mktemp -d "$bin/download.XXXXXXXX")
    trap '/bin/rm -rf "$tmp"' EXIT
    target="uv-$arch-apple-darwin"
    /usr/bin/curl -q -fsL --proto '=https' --connect-timeout 15 --max-time 180 \
        "https://github.com/astral-sh/uv/releases/download/$version/$target.tar.gz" \
        -o "$tmp/uv.tar.gz" || fail "Không tải được bộ cài. Hãy kiểm tra Internet rồi thử lại."
    actual=$(/usr/bin/shasum -a 256 < "$tmp/uv.tar.gz")
    [[ ${actual%% *} == "$checksum" ]] || fail "Tệp tải về bị lỗi. Hãy thử lại."
    /usr/bin/tar -xzf "$tmp/uv.tar.gz" -C "$tmp" "$target/uv"
    /bin/mv "$tmp/$target/uv" "$bin/uv"
    /bin/rm -rf "$tmp"
    trap - EXIT
fi

export UV_PYTHON_INSTALL_DIR="$runtime/python" UV_CACHE_DIR="$runtime/cache"
export UV_MANAGED_PYTHON=1 UV_PYTHON=3.13 UV_NO_CONFIG=1 UV_NO_BUILD=1
export PYTHONDONTWRITEBYTECODE=1
if ! interpreter=$(uv python find --no-project "$UV_PYTHON" 2>/dev/null); then
    uv python install --no-bin "$UV_PYTHON" 2>/dev/null || fail "Không tải được bộ cài. Hãy kiểm tra Internet rồi thử lại."
    interpreter=$(uv python find --no-project "$UV_PYTHON" 2>/dev/null) || fail "Không thể mở bộ cài. Hãy thử lại."
fi
exec "$interpreter" -B "${0:A:h}/viethoa.py" "$1"
