# Việt Hóa Baldur's Gate 3 — Toàn Diện Song Bản 100 / 50 (v4.1.1.7631656.28 • VNT93)

<p align="center">
  <img src="Hướng%20dẫn/Media/BG3_VietHoa_Banner.png" alt="Việt Hóa Baldur's Gate 3 — Song Bản 100 / 50 (VNT93)" width="100%">
</p>

<p align="center">
  <img src="https://img.shields.io/badge/Phi%C3%AAn%20b%E1%BA%A3n-v4.1.1.7631656.28-2ea44f?style=flat-square" alt="Phiên bản: v4.1.1.7631656.28">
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

- **Đại tu văn phong, xưng hô & sắc thái thoại toàn diện (`v4.1.1.7631656.25 – .28`):** Rà soát và tinh chỉnh trọn bộ `232.878` dòng hội thoại, mô tả phép thuật/vật phẩm, sách truyện và giao diện theo chuẩn *Forgotten Realms / D&D 5e*; đối chiếu trực tiếp dữ liệu hệ thống & đồ thị hội thoại có hướng của game (`43.589` nút chuyển tiếp câm và nút giao kim cương) kết hợp 16 lăng kính chuẩn hóa xưng hô 4 ô, thứ bậc anh/chị–em gia tộc, chuyển giọng trở mặt (`HOSTILITY_FLIP`), giới tính ngôi 2/ngôi 3, số nhiều ngôi thứ hai, NPC trẻ em ẩn và khắc phục triệt để lỗi dịch nhầm từ đồng âm trên giao diện/phím bấm.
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

### macOS (Steam)

Hỗ trợ **Việt 100** và **Việt 50** cho bản Steam cài ở vị trí mặc định trên Mac. Lần đầu cài Việt hóa cần kết nối Internet.

1. Giữ ngôn ngữ game trong Steam là **English**. Nếu mới cài game, mở đến menu chính một lần. **Thoát hẳn game** trước khi cài Việt hóa.
2. Trên GitHub, chọn **Code → Download ZIP** rồi giải nén toàn bộ. Trong Finder, mở thư mục **`macOS`** và nhấp đúp **`Chay-Viet-Hoa.command`**.
3. Gõ **`1`** hoặc **`2`** rồi nhấn **Enter**. Cả hai bản đều dịch cốt truyện, hội thoại và mô tả sang tiếng Việt.
   - **`1` – Việt 100** (mặc định) dịch cả tên phép, kỹ năng và trang bị, ví dụ *Cầu lửa* và *Đại kiếm*.
   - **`2` – Việt 50** giữ nhiều tên tiếng Anh như *Fireball* và *Greatsword* để tiện tra cứu.
4. Terminal sẽ hỏi bạn có muốn mở game ngay, sau đó hỏi có muốn đóng cửa sổ Terminal. Với mỗi câu hỏi, gõ **`Y`** (Yes) hoặc **`N`** (No) rồi nhấn **Enter**. Chỉ nhấn **Enter** là chọn **`Y`**.
5. Nhấn **PLAY**. Khi thấy **“Nhấn phím bất kỳ để tiếp tục”** trong game là bạn đã cài thành công.

Trên Mac, hãy thoát game rồi nhấp đúp **`Chay-Viet-Hoa.command`** để đổi bản hoặc **`Go-Viet-Hoa.command`** để gỡ Việt hóa.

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
<summary><strong>v4.1.1.7631656.28 (29-12-2026 — Đồng bộ xưng hô theo đồ thị hội thoại & dữ liệu hệ thống game)</strong></summary>

- **Quét 16 lăng kính kết hợp đồ thị hội thoại có hướng & ưu tiên 100% mô tả hệ thống game:**
  - Đối chiếu trực tiếp toàn bộ bảng nhân vật, tóm tắt cảnh (`synopsis`), ghi chú biên kịch (`node_context`), cờ kiểm tra (`check_flags`) và đồ thị hội thoại có hướng (bao gồm nút giao kim cương và `43.589` nút chuyển tiếp câm `Jump`/`Alias`/`RollResult`) để phát hiện các cú nhảy xưng hô xuyên tệp mà bản dịch phẳng không thấy.
- **Hiệu chỉnh chính xác `99` dòng hội thoại gốc đồng bộ cả `TIẾNG VIỆT 100` & `TIẾNG VIỆT 50` (`0 / 468.724` lỗi QA):**
  - **Chuỗi hội thoại & nhánh rẽ chính:** Liền mạch hoàn toàn chuỗi KO 4 nút của *Zevlor* (`DEN_TieflingLeader`), *Jeorna*, *Nine-Fingers Keene* (kể cả cảnh đối chất *Minsc*), *Lorroakan*, nhánh phản bội Xưởng đúc & Rivington của *Wulbren*, *Jaheira & Thuyền trưởng Leafsong* tại Đền Bhaal, *Thám tử Valeria* sau vụ Dolor (`5/5` câu `tôi – cậu`), ký ức *Cô hầu gái BrainReader* (`9/9` câu), *Boss Friol*, *Trung sĩ Thrinn*, *Oskar Fevras*, *Golbraith*, *Shadowheart*, *Dame Aylin* (`"Ta và nàng"` loại trừ người nghe) và *Minsc*.
  - **Nhất quán toàn cục & chuỗi thoại xuyên tệp:** Thống nhất `27/27` dòng của *Marcoryl* (`tôi/chúng tôi – các người`), chuỗi *Barcus Wroot* & *Zanner Toobin* tại Xưởng đúc, *Asharak* & *Memnos*, *Head Clerk Meadhoney* (`tôi – ngài`), *Cai ngục Tháp Trăng Mọc*, *Wulbren* trong ngục, *Anders*, *Novice Grumm*, *Hề Dribbles* (câu chẻ đôi giữa hai tệp), *Thợ rèn Gyldro*, *Blaze Elin*, vong hồn *Kerri Evenfield*, *Danis* cùng các thị dân Baldur's Gate.
  - **Kiểm chứng hồi quy `100%`:** Vượt trọn bộ `15/15` trình kiểm thử hồi quy lũy kế (`V3.4` ➔ `V3.18`), `7/7` bài kiểm thử C++ (`test_harness.exe`), `test_imgui_check.exe`, `6/6` AOB và toàn vẹn `3/3` ảnh `LoadingScreen`.

</details>

<details>
<summary>Xem chi tiết các phiên bản trước (v4.1.1.7631656.22 → v4.1.1.7631656.27)</summary>

- **v4.1.1.7631656.27 (29-12-2026 — Đại tu & chuẩn hóa toàn diện xưng hô, vai vế, gia tộc & giới tính):**
  - Thực hiện 13 vòng rà soát xưng hô chuyên sâu 16 lăng kính đối chiếu đa ngôn ngữ (`Đức / Nga / Nhật / Trung`) và chuẩn hóa hơn **`700+` dòng gốc + `88` dòng giới tính** đồng bộ cả **`TIẾNG VIỆT 100`** và **`TIẾNG VIỆT 50`** (`0 / 468.724` lỗi QA).
  - **Thứ bậc gia tộc & anh/chị–em ruột:** Đồng bộ 100% vai vế cho *Sorn & Nym Orlith* (`anh trai / em gái` cả 7 dòng thoại nền), *Korrilla & Hope* (`chị / em gái` cả 3 quyển ghi chép lẫn hội thoại), *Arka & Kanon* (`chị gái / em trai`), *Rolan / Lia / Cal* (`anh cả / chị / em út`), *Dalyria / Petras*, *Mayrina / Johl / Demir*, *Figaro / Carmen* và gia đình *Jaheira*.
  - **Nhất quán hồ sơ nhân vật & chuyển giọng trở mặt:** Khóa chuẩn *Ketheric Thorm* (`0` `bạn`), *Dame Aylin* (`298/298`), *Sarevok*, *Kar'niss* (`229/229`), *He Who Was* (tách riêng 21 câu nhập hồn Madeline), *Thám tử Valeria* (`133/133` `tôi – cậu`, giữ cú lật giọng `Ngươi`), *Derryth Bonecloak* (`254/254`), *Ettvard Needle* (`57/57`), *Lucretious* (`44/44`), *Abdirak* (`74/74`), *Manip Falcäo* (`14/14`), *Saer Grotpoll*, *Youth Varrl*, *Slick Inatra*, *Umbrenne*; xóa sạch `0/57.154` xung đột `tôi + mày` trên lời thoại Người chơi.
  - **Độ tuổi ẩn, giới tính ngôi 2/ngôi 3 & câu song sinh cao trào:** Chuẩn hóa *Cậu Bé Hàu Dringo*, *Li'l Fezmor*, *Gấu Cú Con*, *Ptaris* (`51/51`); sửa `49` dòng trẻ Tiefling gọi bé gái *Mol* & *Ide* thành `cô ấy / chị ấy`; sửa câu mở màn tàu Nautiloid gọi *Lae'zel* là `cô`; sửa câu cao trào **Astarion → Cazador** (*"Đến lúc ta thế chỗ ngươi rồi."*), chuỗi thơ **Bernard → Lenore** (`anh – em`), **Z'rell → Minthara** số ít (`Ngươi`), **Ulma**, **Minsc**, **Minthara**, **Sazza**, tiêu đề *Baldur's Mouth*, thư phẫn nộ *Isobel* và `5` từ đồng âm giao diện.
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
