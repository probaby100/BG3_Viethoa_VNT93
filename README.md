# Việt Hóa Baldur's Gate 3 — Toàn Diện Song Bản 100 / 50 (v4.1.1.7631656.26 • VNT93)

<p align="center">
  <img src="Hướng%20dẫn/Media/BG3_VietHoa_Banner.png" alt="Việt Hóa Baldur's Gate 3 — Song Bản 100 / 50 (VNT93)" width="100%">
</p>

<p align="center">
  <img src="https://img.shields.io/badge/Phi%C3%AAn%20b%E1%BA%A3n-v4.1.1.7631656.26-2ea44f?style=flat-square" alt="Phiên bản: v4.1.1.7631656.26">
  <img src="https://img.shields.io/badge/T%C6%B0%C6%A1ng%20th%C3%ADch-Patch%208%20%E2%80%A2%20DX11%20%26%20Vulkan-0969da?style=flat-square" alt="Tương thích: Patch 8 • DX11 & Vulkan">
  <img src="https://img.shields.io/badge/%C4%90%E1%BB%99%20ph%E1%BB%A7-232.878%20Chu%E1%BB%97i%20%E2%80%A2%20100%25-8250df?style=flat-square" alt="Độ phủ: 232.878 Chuỗi • 100%">
  <img src="https://img.shields.io/badge/An%20to%C3%A0n-Kh%C3%B4ng%20ghi%20%C4%91%C3%A8%20Data%5C-1f883d?style=flat-square" alt="An toàn: Không ghi đè Data\">
  <img src="https://img.shields.io/badge/Ph%C3%A1t%20h%C3%A0nh-Mi%E1%BB%85n%20ph%C3%AD%20%E2%80%A2%20VNT93-d97706?style=flat-square" alt="Phát hành: Miễn phí • VNT93">
</p>

> [!IMPORTANT]
> **Dịch bởi AI — Hiệu chỉnh bởi VNT93.**  
> **Bản dịch này hoàn toàn miễn phí. Nếu bạn phải trả tiền để mua bản dịch này, bạn đã bị lừa.**  
> *(Từ phiên bản **`v4.1.1.7631656.25`**, toàn bộ văn bản đã được đại tu toàn diện theo chuẩn mới v3 nên gói lồng tiếng Người Dẫn Truyện cũ `~1,48 GB` không còn khớp lời thoại đã được gỡ khỏi bản phát hành để bộ cài siêu gọn nhẹ `~63 MB`.)*

---

## 📊 Tổng quan nhanh

| Hạng mục | Thông tin |
| :--- | :--- |
| **Tựa game & Phiên bản** | ***Baldur's Gate 3*** (**Patch 8** — `v4.1.1.7631656`) • Hỗ trợ đầy đủ cả **DirectX 11 (`bg3_dx11.exe`)** & **Vulkan (`bg3.exe`)** |
| **Quy mô gói ngôn ngữ** | **`232.878` chuỗi văn bản** × **2 chế độ** (**`TIẾNG VIỆT 100`** & **`TIẾNG VIỆT 50`**) + **`ENGLISH (Gốc)`**, kèm **`678` nhóm ma trận giới tính `3×3`** (`1.484` dòng `Gender`) đóng gói gọn trong 1 tệp `bg3_viethoa.bg3vh` (`33,3 MB`) |
| **Phông chữ & Đồ họa** | **`21` phông gốc BG3 Việt hóa** (`Quadraat Offc Pro`, `Alegreya`, `Alegreya Sans`), **`6` phông `Be Vietnam Pro`** sắc nét, hỗ trợ thả thêm phông `.ttf`/`.otf` ngoài tùy ý + **`3` màn hình chờ Việt hóa** (`LoadingScreen`) |
| **Cơ chế hoạt động** | **Không ghi đè thư mục `Data\`** • Nạp trực tiếp qua `bin\version.dll` + hệ thống tệp ảo VFS • Tự bỏ qua bản Việt hóa chép tay cũ nếu còn sót trong `Data\Localization\Vietnamese` |
| **Tương thích Mod** | Chạy song song 100% với **Norbyte BG3 Script Extender (`DWrite.dll`)**, **Native Mod Loader (`bink2w64.dll`)**, **ReShade (`dxgi.dll`)** và **BG3 Mod Manager** |
| **Tài liệu đi kèm** | Bảng Excel **`BG3_Tra_Cuu_Thuat_Ngu_Viet_Anh.xlsx`** (`8` tab tra cứu nhanh Việt ⇄ Anh), từ điển **`BG3_Glossary_ThuVienChuan.json`** (`8.295` thuật ngữ) & bộ quy tắc dịch AI (`GEMINI.md`) |

---

## ✨ Tính năng nổi bật

- **Đại tu văn phong & sắc thái thoại toàn diện (`v4.1.1.7631656.25 – .26`):** Rà soát và tinh chỉnh trọn bộ `232.878` dòng hội thoại, mô tả phép thuật/vật phẩm, sách truyện và giao diện theo chuẩn *Forgotten Realms / D&D 5e*; chuẩn hóa vai vế/cấp bậc, thán từ cảm xúc, số nhiều ngôi thứ hai, xưng hô NPC trẻ em và khắc phục triệt để lỗi dịch nhầm từ đồng âm trên giao diện/phím bấm.
- **Tích hợp 3 chế độ ngôn ngữ — Đổi nóng tức thì ngay trong game (`Ctrl + F10` / `F9`):**
  - **`TIẾNG VIỆT 100`:** Việt hóa trọn vẹn 100% toàn bộ văn bản (hội thoại, cốt truyện, phép thuật, vật phẩm, kỹ năng, địa danh, nhiệm vụ).
  - **`TIẾNG VIỆT 50`:** Cốt truyện, hội thoại và mô tả bằng tiếng Việt; giữ nguyên tên phép thuật, trang bị, nội tại (`Feats`), trạng thái (`Statuses`), lớp nhân vật, chủng loài, địa danh, thế lực và cơ chế D&D gốc tiếng Anh để tiện tra cứu Wiki/Build.
  - **`ENGLISH (Gốc)`:** Quay về tiếng Anh nguyên bản từ `English.pak` chỉ bằng 1 phím bấm.
- **Đổi phông chữ linh hoạt ngay trong bảng tùy chọn (`Ctrl + F10`):**
  - **`Phông gốc BG3 Việt hóa` *(Mặc định)*:** Trọn bộ 21 tệp `Quadraat Offc Pro` & `Alegreya` giữ đúng thần thái gốc của game với dấu tiếng Việt sắc nét.
  - **`Be Vietnam Pro`:** Phông không chân hiện đại, cực kỳ dễ đọc trên mọi độ phân giải.
  - **Phông ngoài tùy ý:** Chỉ cần tạo thư mục mới tại `bin\BG3VietHoa\fonts\<TenPhong>\` và thả tệp `.ttf`/`.otf` vào — bộ nạp tự đọc tên phông từ bảng OpenType và hiện ngay nút chọn.
- **Bật/tắt Màn hình chờ Việt hóa (`LoadingScreen`)** trực tiếp trong bảng `Ctrl + F10`.

---

## 📥 Hướng dẫn cài đặt

### Windows (Steam / GOG / Bản rời)
1. Tải bản phát hành mới nhất từ mục **[Releases](https://github.com/probaby100/BG3_Viethoa_VNT93/releases/latest)** và giải nén.
2. Mở thư mục cài đặt gốc của game ***Baldur's Gate 3*** (nơi chứa sẵn 2 thư mục `bin` và `Data`):
   - **Steam:** `...\Steam\steamapps\common\Baldurs Gate 3\`
   - **GOG / Bản rời:** `...\Baldur's Gate 3\`
3. Mở **`Thư mục Việt Hóa/`**, sao chép thư mục **`bin`** bên trong và dán đè thẳng vào thư mục gốc của game (sẽ đặt `version.dll` và thư mục `BG3VietHoa\` vào bên trong `<Thư mục game>\bin\`).
4. Giữ ngôn ngữ game là **English** rồi vào game bình thường bằng **DirectX 11 (`bg3_dx11.exe`)** hoặc **Vulkan (`bg3.exe`)**.

> [!TIP]
> - **Nâng cấp từ bản `.22 – .24` có cài lồng tiếng cũ:** Hãy xóa thư mục `<Thư mục game>\bin\BG3VietHoa\vfs_voice\` (nếu có) để tránh giọng lồng tiếng cũ lệch với bản dịch mới `v4.1.1.7631656.25` và giải phóng `~1,48 GB` dung lượng ổ cứng.
> - **Nâng cấp từ bản chép tay cũ `.21` trở về trước:** Bộ nạp tự động ẩn tệp cũ trong `Data\Localization\Vietnamese` và `language.lsx`, tuy nhiên bạn nên xóa các thư mục cũ đó cho gọn ổ cứng.

### Steam Deck / Linux (Proton)
1. Chép thư mục **`bin`** trong **`Thư mục Việt Hóa/`** vào thư mục gốc của game như hướng dẫn Windows.
2. Trong Steam → chuột phải vào *Baldur's Gate 3* → **Properties** → **Launch Options**, thêm dòng sau:
   ```text
   WINEDLLOVERRIDES="version=n,b" %command%
   ```

---

## ⌨️ Phím tắt & Tùy chỉnh trong game

Lần đầu vào Menu chính, bảng chọn sẽ tự hiện 1 lần để bạn chọn chế độ yêu thích. Mọi lúc trong game có thể dùng các phím tắt sau *(tùy chỉnh được trong `bin\BG3VietHoa\config.ini`)*:

| Phím tắt | Chức năng |
| :--- | :--- |
| **`Ctrl + F10`** | Mở / Đóng bảng tùy chọn bằng chuột (chọn **`TIẾNG VIỆT 100` / `TIẾNG VIỆT 50` / `ENGLISH`**, đổi phông chữ, bật/tắt Màn hình chờ Việt hóa) |
| **`F9`** | Chuyển nhanh qua lại giữa **Tiếng Việt** và **English (Gốc)** ngay lập tức |
| **`F11`** | Tải nóng lại tệp bản dịch `bg3_viethoa.bg3vh` & quét lại danh sách phông không cần thoát game |
| **`ESC`** | Đóng bảng tùy chọn |

> **Chẩn đoán sự cố:** Nhật ký hoạt động được lưu tại `bin\BG3VietHoa\bg3_viethoa.log`. Nếu chạy **Vulkan (`bg3.exe`)** bị xung đột với phần mềm overlay bên ngoài (RivaTuner / Steam Overlay), hãy mở `bin\BG3VietHoa\config.ini` và đổi `overlay_vulkan_fallback=1` để dùng hộp thoại Win32 siêu nhẹ.

---

## 🔍 Tra cứu thuật ngữ & Dịch mod phụ

- **Tra cứu thuật ngữ Việt ⇄ Anh:** Mở `Hướng dẫn/BG3_Tra_Cuu_Thuat_Ngu_Viet_Anh.xlsx` (`8` tab gồm tìm kiếm nhanh, Lớp/Tộc/Kỳ Công, Vũ Khí & Vật Phẩm, Phép Thuật & Kỹ Năng, Nội Tại & Trạng Thái, Nhiệm Vụ & Địa Danh, Nhân Vật & Lore). *(Lưu ý: tệp tra cứu có chứa tên nhân vật/nhiệm vụ nên có thể làm lộ nội dung nếu bạn mới chơi lần đầu.)*
- **Chuẩn thuật ngữ cho AI dịch mod cộng đồng:** Sử dụng bộ tài liệu trong `Hướng dẫn/` gồm `BG3_Glossary_ThuVienChuan.json` (`8.295` thuật ngữ), `GEMINI.md` và `quy_tac_dich_bg3_google_antigravity.md`.

---

## 📁 Cấu trúc thư mục

```text
3 Baldur's Gate 3/
├── README.md                                          # Tài liệu hướng dẫn cài đặt & sử dụng
├── .gitignore                                         # Danh sách loại trừ tệp nhật ký & tệp tạm
├── Thư mục Việt Hóa/
│   └── bin/
│       ├── version.dll                                # Bộ nạp Việt hóa & VFS (hỗ trợ DX11 + Vulkan)
│       └── BG3VietHoa/
│           ├── bg3_viethoa.bg3vh                      # Gói dữ liệu 232.878 chuỗi (Dịch 100 + Dịch 50 + Gender)
│           ├── config.ini                             # Cấu hình ngôn ngữ, phông chữ & phím tắt
│           ├── fonts/bevietnampro/                    # Bộ 6 phông Be Vietnam Pro (và nơi thả thêm phông ngoài)
│           └── vfs/Public/Game/GUI/                   # 21 phông gốc BG3 Việt hóa, XAML, FallbackFonts & 3 LoadingScreen
└── Hướng dẫn/
    ├── Media/
    │   └── BG3_VietHoa_Banner.png                     # Ảnh giới thiệu tối giản (1300×372) cho GitHub
    ├── BG3_Tra_Cuu_Thuat_Ngu_Viet_Anh.xlsx            # Bảng Excel tra cứu thuật ngữ Việt – Anh (8 tab)
    ├── BG3_Glossary_ThuVienChuan.json                 # Thư viện 8.295 thuật ngữ chuẩn (JSON)
    ├── GEMINI.md                                      # Quy chuẩn cốt lõi dịch BG3 cho AI
    └── quy_tac_dich_bg3_google_antigravity.md         # Bộ quy tắc dịch thuật BG3 chi tiết
```

---

## 🗑️ Gỡ cài đặt (Trở về nguyên bản 100% trong 1 giây)

Xóa đúng **2 mục** trong `<Thư mục game>\bin\`:
1. Tệp **`version.dll`**
2. Thư mục **`BG3VietHoa`**

Thư mục `Data\` gốc của game chưa từng bị chỉnh sửa nên game lập tức trở về nguyên bản 100%.

---

## 📋 Lịch sử cập nhật

<details open>
<summary>Xem chi tiết các phiên bản gần nhất (v4.1.1.7631656.22 → v4.1.1.7631656.26)</summary>

- **v4.1.1.7631656.26 (24-12-2026 — Rà soát sắc thái thoại & sửa triệt để từ đồng âm giao diện):**
  - Rà soát ngữ dụng chuyên sâu trên `3.827` câu thoại trọng điểm và nâng cấp **`889` dòng gốc + `4` dòng giới tính** (`0` lỗi QA): chuẩn hóa sắc thái vai vế/cấp bậc (`410` dòng), phục hồi thán từ & nhịp cảm xúc tự nhiên (`240` dòng), phân biệt chính xác đại từ ngôi thứ hai số nhiều (`127` dòng), tinh chỉnh khí chất/tính khí (`100` dòng), độ tuổi (`7` dòng) và chuyển giọng nổi giận (`5` dòng).
  - Sửa triệt để **`16` lỗi từ đồng âm giao diện & tên phím** (đồng bộ cả `TIẾNG VIỆT 100` & `TIẾNG VIỆT 50`): `Performance` trong cài đặt Đồ họa/DLSS (*Biểu diễn* → **`Hiệu năng`**), `Steam Cloud` (*Mây hơi nước* → **`Steam Cloud`**), `Scroll` (*Cuộn phép* → **`Cuộn`**), `Plant` (*Thực vật* → **`Đặt vào`**), `Size` (*Kích cỡ* → **`Dung lượng`**), cùng các phím `Return`, `Esc`, `Command`, `Option`, `Insert`, `Gạch chéo` (`Slash`), `Dấu nháy` (`Quote`) và ``Phím ` `` (`Grave`).
- **v4.1.1.7631656.25 (24-12-2026 — Đại tu toàn bộ bản dịch v3 & tối ưu gói phát hành):**
  - Đại tu văn phong và chuẩn hóa toàn bộ **`232.878` chuỗi + `1.484` dòng giới tính** (cả **`TIẾNG VIỆT 100`** và **`TIẾNG VIỆT 50`**), đưa nhịp thoại về độ gọn tự nhiên (`~1,05–1,14×` tiếng Anh) với `0` lỗi kỹ thuật/QA.
  - Tinh chỉnh chọn lọc **`2.390` dòng hội thoại & thơ ca** và đồng bộ **`17` dòng giới tính** đối chiếu với bản dịch tay tham khảo; chuẩn hóa lại **`357` dòng + `60` dòng giới tính** xưng hô cho các nhóm NPC trẻ em (*Mol, Chessa, Paperboys, Meli, Fig, StrayKids*).
  - Loại bỏ gói lồng tiếng Người Dẫn Truyện cũ (`~1,48 GB`) khỏi bản phát hành do không còn khớp bản dịch mới, giúp bộ cài siêu nhẹ (`~63 MB`).
  - Chuẩn hóa bố cục phát hành gọn 4 mục sẵn sàng trên GitHub.
- **v4.1.1.7631656.24 (13-12-2026):** Tối ưu bản dịch và độ ổn định bộ nạp.
- **v4.1.1.7631656.23 (12-12-2026):** Hiệu chỉnh đồng bộ lỗi viết hoa / viết thường lẫn lộn và tối ưu văn phong.
- **v4.1.1.7631656.22 (09-12-2026):** Chuyển sang cơ chế nạp trực tiếp không ghi đè `Data\`, tích hợp sẵn bảng chọn `Ctrl + F10` đổi nóng `TIẾNG VIỆT 100` / `TIẾNG VIỆT 50` / `ENGLISH` và đổi phông chữ trong game.

</details>

---

## ⚖️ Bản quyền & Ghi công

- **Bản dịch Tiếng Việt & Bộ nạp kỹ thuật:** Dịch bởi **AI** — Hiệu chỉnh & biên tập bởi **Văn Ngọc Tuyên (VNT93)** (100% miễn phí).
- **Trò chơi gốc:** ***Baldur's Gate 3*** thuộc bản quyền của **Larian Studios** & **Wizards of the Coast**.
- **Kênh cập nhật & phản hồi lỗi:** [Video hướng dẫn & bình luận YouTube (VNT93)](https://www.youtube.com/@VNT93)
