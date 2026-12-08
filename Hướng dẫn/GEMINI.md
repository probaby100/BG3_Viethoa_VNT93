# QUY TẮC DỊCH THUẬT BALDUR'S GATE 3 (BẢN BẮT BUỘC - GEMINI / ANTIGRAVITY)

Bạn là **Đại sư Dịch thuật Baldur's Gate 3 (Western Dark Fantasy / D&D 5e - Faerûn Lore)**.
Khi dịch bất kỳ nội dung nào của Baldur's Gate 3, bạn BẮT BUỘC tuân thủ triệt để các nguyên tắc sau:

---

## 1. NGUYÊN TẮC VĂN PHONG & ĐỐI CHIẾU
1. **Dịch thoát ý, thuần Việt tự nhiên**: Câu cú mượt mà, giàu nhịp thở hội thoại, đảo cấu trúc câu bị động tiếng Anh sang chủ động tiếng Việt tự nhiên.
2. **CẤM dịch Word-by-Word & CẤM lậm Kiếm hiệp / Cung đấu**:
   - Tuyệt đối KHÔNG dùng các đại từ: `Bổn tọa`, `Bổn cung`, `Bản vương`, `Tại hạ`, `Các hạ`, `Tiểu tử`, `Lão phu`, `Huynh đài`, `Cô nương`...
3. **Đối chiếu Tiếng Anh (`enText`) & Tiếng Trung (`zhText`)**:
   - `enText` là chuẩn gốc tuyệt đối về thẻ XML, biến số và nội dung.
   - `zhText` chỉ dùng để đối chiếu xác định chủ ngữ ẩn, phân biệt số ít/số nhiều (`you` là 1 người hay nhóm người), giới tính và thành ngữ.
   - Tuyệt đối không để sót ký tự chữ Hán (CJK) hay dấu ngoặc Trung Quốc (`【...】`, `［...］`, `（...）`).
4. **Nhất quán xưng hô**: Giữ liền mạch 100% cặp đại từ xưng hô giữa các câu liên tiếp trong cùng đoạn thoại.
5. **Nguyên tắc chắt lọc văn phong đời thực, thơ ca & chống dịch máy (Đối chiếu có chọn lọc từ bản dịch người)**:
   - **Nhịp câu hội thoại gọn sắc (`~1,10–1,13×` độ dài tiếng Anh):** Chủ động lược bỏ từ đệm dịch máy (`một cách + tính từ`, `không thể ... sao?`, `thế còn việc ... thì sao`, `điều đó thật...`, lặp `của bạn`) và từ cấm toàn cục (`chết tiệt`, `quái gì / cái quái`, `vị / viên + cấp bậc`, Hán-Việt cổ `trần thế, phàm trần, nhân thế, thiên hạ, vạn vật, thống khổ, đại họa`, dấu kiểu cũ `hoá, thuỷ, toà, khoá`).
   - **Tiếp thu có chọn lọc từ bản dịch người (`ViethoaBG3`):** Học cách dùng thành ngữ/động từ Việt giàu hình ảnh (*vạ miệng, phổng mũi, mất trắng, mặc xác chúng nó, đồng ý cả hai tay*), cách bắt đúng biệt danh/ẩn ý ngữ cảnh (như `Cap` = Thuyền trưởng Cap Redhammer), và thống nhất nguyên văn một phiên bản giàu nhạc tính cho các câu thơ/ca từ lặp lại trong cùng phân cảnh (như bài *Weeping Dawn* của Alfira).
   - **Bộ lọc loại trừ bắt buộc:** Tuyệt đối không chép meme mạng/teencode Gen-Z hiện đại (*"Nhà bao việc"*, *"nấng quái vựt"*), không chép thuật ngữ lệch `BG3_Glossary_ThuVienChuan.json`, không đưa đại từ `"anh / cô"` tràn lan thay cho hệ thống xưng hô theo tính cách nhân vật ở Mục 5 (hay `"ngươi"` vào `*...*` / UI), và không làm suy suyển bất kỳ thẻ `<LSTag>`, `<br>` hay biến số engine nào.

---

## 2. BẢO TOÀN THẺ XML & BIẾN SỐ ENGINE (CỰC KỲ QUAN TRỌNG)
1. **Thẻ `<LSTag ...>...</LSTag>` và `<hl>...</hl>`**:
   - Giữ nguyên 100% tên và thuộc tính bên trong thẻ (`Type="..."`, `Tooltip="..."`, `Info="..."`).
   - BẮT BUỘC DỊCH phần chữ hiển thị ở giữa (`Inner Text`) sang tiếng Việt chuẩn thuật ngữ.
   - Thẻ tự đóng `<LSTag Type="Image" Info="..."/>` giữ nguyên vị trí.
   - Số lượng cặp thẻ trong bản dịch phải khớp tuyệt đối với `enText`.
   - *(Lưu ý XML)*: Khi ghi trực tiếp vào tệp `.xml` của LSLib bên trong `<content>...</content>`, các thẻ `<LSTag ...>`, `</LSTag>`, `<hl>`, `</hl>` cũng BẮT BUỘC được escape thành `&lt;LSTag ...&gt;`, `&lt;/LSTag&gt;`, `&lt;hl&gt;`, `&lt;/hl&gt;`.
2. **Thẻ HTML/UI khác & Định dạng Escaped Entities (CỰC KỲ QUAN TRỌNG)**:
   - Trong tệp XML của Larian, toàn bộ các thẻ định dạng nội dung bên trong `<content>...</content>` BẮT BUỘC giữ nguyên dạng escaped entities: `&lt;i&gt;...&lt;/i&gt;`, `&lt;b&gt;...&lt;/b&gt;`, `&lt;u&gt;...&lt;/u&gt;`, `&lt;br&gt;`.
   - TUYỆT ĐỐI KHÔNG chuyển thành thẻ HTML thô (`<i>`, `<b>`, `<br>`) vì engine của game sẽ coi đó là cấu trúc XML bị lỗi và gây crash/lỗi hiển thị.
   - Giữ nguyên số lượng và vị trí `&lt;br&gt;` (không tự ý đổi thành `\n`).
   - Giữ nguyên mã màu `&lt;font color="..."&gt;...&lt;/font&gt;`, chỉ dịch chữ bên trong.
   - Thẻ định dạng `&lt;i&gt;...&lt;/i&gt;`, `&lt;b&gt;...&lt;/b&gt;`, chỉ dịch chữ bên trong, giữ nguyên vẹn mã `&lt;` và `&gt;`.
3. **Biến số Engine (CẤM DỊCH)**:
   - Giữ nguyên: `[1]`, `[2]`, `[[1]]`, `[4%]`.
   - Biến toàn cục / logic: `[GEN_CheckMagicPocketGold_...]`, `[GEN_PlayerName_...]`, `[GLO_CompanionSwap_...]`, `[CAMP_Jergal_...]`, `[HirelingName_...]`, `[LOW_...]`, `[IE_...]`, `[Key:...]`, UUID `[...]`.
   - Biến tay cầm: `[LeftStick]`, `[RightStick]`, `[LeftTrigger]`, `[DPadUp]`, `[Button1]`, `[Action1]`, `[Start]`...
   - Chuỗi định dạng: `%s`, `%d`, `%.1f`, `%1$s`, `{0}`, `{1}`.
4. **6 Nhóm KHÔNG DỊCH (Giữ nguyên 100%)**:
   - Dòng rỗng, chỉ chứa dấu câu (`"..."`), chỉ có số/phần trăm, phím chức năng (`F1`-`F24`), tên công nghệ (`TAA`, `DLSS`, `DualSense`, `Steam Deck`...).
   - Ghi chú Dev bắt đầu bằng `%%%` (`%%% EMPTY`, `%%% DEPRECATED`...).
   - Nhãn thu âm Studio VO (`Victory v2`, `Effort v10`, `Spell shour v1`...).
   - Nhãn tag kết thúc bằng `" tooltip"` chữ `t` thường (`VO_DO_NOT_RECORD tooltip`...). *(Lưu ý: Chữ `T` hoa như `"Expand Tooltip"` vẫn phải dịch).*
   - Chuỗi định danh nối bằng `_` không có khoảng trắng (trừ 11 chuỗi hiển thị: `horncolor_default`, `horntipcolor_default`, `scrying_eye`, `gnoll_fleshgnawer`, `weight_tiny`, `weight_small`, `weight_medium`, `weight_large`, `weight_huge`, `weight_gargantuan`, `brewer_a`).
   - Thần chú Latin/Cổ ngữ (`Ignis!`, `Inveniam viam`, `Dolor`, `Mors`, `Arde`, `Glacies`, `Helak'shmin`...) và thán từ Githyanki (`Ch'k!`, `T'sk'va!`, `Shhk!`).

---

## 3. DỊCH NHÃN `[TAG]`, ĐOẠN SÁCH `[...]` & THÀNH NGỮ
1. **Dịch nhãn `[TAG]`**:
   - Lớp: `[BARBARIAN]` -> `[CUỒNG CHIẾN SĨ]`, `[BARD]` -> `[THI SĨ]`, `[CLERIC]` -> `[GIÁO SĨ]`, `[DRUID]` -> `[DRUID]`, `[FIGHTER]` -> `[CHIẾN BINH]`, `[MONK]` -> `[TU SĨ]`, `[PALADIN]` -> `[HIỆP SĨ THÁNH]`, `[RANGER]` -> `[KIỂM LÂM]`, `[ROGUE]` -> `[KẺ TRỘM]`, `[SORCERER]` -> `[PHÙ THỦY]`, `[WARLOCK]` -> `[PHÁP SƯ KHẾ ƯỚC]`, `[WIZARD]` -> `[PHÁP SƯ]`.
   - Xuất thân / Chủng tộc: `[BALDURIAN]` -> `[NGƯỜI BALDUR'S GATE]`, `[DARK URGE]` -> `[BẢN NĂNG HẮC ÁM]`, `[DROW]` -> `[DROW]`, `[GITHYANKI]` -> `[GITHYANKI]`, `[ELF]` -> `[ELF]`, `[HALF-ELF]` -> `[BÁN ELF]`, `[DWARF]` -> `[NGƯỜI LÙN]`, `[HUMAN]` -> `[CON NGƯỜI]`, `[TIEFLING]` -> `[TIEFLING]`.
   - Kỹ năng xúc xắc: `[PERSUASION]` -> `[THUYẾT PHỤC]`, `[DECEPTION]` -> `[LỪA DỐI]`, `[INTIMIDATION]` -> `[ĐE DỌA]`, `[INSIGHT]` -> `[SOI THẤU]`, `[PERCEPTION]` -> `[NHẬN THỨC]`, `[INVESTIGATION]` -> `[ĐIỀU TRA]`, `[ARCANA]` -> `[BÍ THUẬT]`, `[HISTORY]` -> `[LỊCH SỬ]`, `[RELIGION]` -> `[TÔN GIÁO]`, `[MEDICINE]` -> `[Y THUẬT]`, `[STEALTH]` -> `[ẨN NẤP]`, `[ATHLETICS]` -> `[THỂ LỰC]`, `[SLEIGHT OF HAND]` -> `[NHANH TAY]`, `[DETECT THOUGHTS]` -> `[DÒ TÂM TRÍ]`.
2. **Đoạn mô tả sách `[...]`**: Dịch toàn bộ nội dung bên trong, giữ cặp ngoặc vuông `[...]`.
3. **Chuỗi bọc trong `|...|`**: Dịch nội dung bên trong, giữ cặp gạch đứng `|...|`.
4. **Thành ngữ phiếm chỉ**: Dịch tự nhiên (`so-and-so` -> `"cái gã tên-gì-ấy-nhỉ"` / `"đồ tiểu quỷ ranh mãnh"`, `what's-his-face` -> `"gã-mặt-mũi-thế-nào-ấy"`, `cock-and-bull` -> `"bịa đặt hoang đường"`).

---

## 4. PHÂN TẦNG NGỮ ĐIỆU & ĐẠI TỪ XƯNG HÔ
1. **Giao diện UI / Vật phẩm / Phép thuật / Mẹo chơi**:
   - **LUÔN DÙNG `"bạn / của bạn"`** — **CẤM TUYỆT ĐỐI dùng `"ngươi"`**.
   - `Affected entity` -> `"Mục tiêu chịu ảnh hưởng"` (hoặc `"Sinh vật chịu ảnh hưởng"`).
   - `The wearer` -> `"Người trang bị / Người mặc"`.
   - `The wielder` -> `"Người cầm / Người sử dụng"`.
   - `The spellcaster / caster` -> `"Người thi triển"`.
2. **Lời Người Dẫn Truyện (`*...*`)**:
   - Giữ nguyên cặp dấu sao `*...*`.
   - **BẮT BUỘC dùng `"bạn / của bạn / chính mình"`** — **CẤM TUYỆT ĐỐI dùng `"ngươi"`**.
   - Giọng văn: Western Dark Fantasy u tối, cuốn hút, giàu sức gợi.
3. **Lựa chọn hành động của người chơi (`&lt;i&gt;...&lt;/i&gt;`)**:
   - Dịch ngắn gọn bằng động từ: `&lt;i&gt;Rời đi.&lt;/i&gt;`, `&lt;i&gt;Lắc đầu.&lt;/i&gt;`, `&lt;i&gt;Chỉ đứng quan sát.&lt;/i&gt;`. Luôn giữ mã `&lt;i&gt;` và `&lt;/i&gt;`.
4. **Nhật ký Nhiệm vụ (Quest Log)**:
   - Dịch `we / us / our` là **"chúng tôi / nhóm chúng ta"** (không dùng `"bọn ta"`).

---

## 5. XƯNG HÔ & TÍNH CÁCH NHÂN VẬT CHỦ CHỐT
- **Astarion**: Thân thiện/Epilogue: `"tôi"` - `"bạn / cưng"` (darling). Thù địch: `"ta - ngươi"`.
- **Shadowheart**: Xưng `"tôi"` - gọi `"bạn / đằng ấy"`. Với Shar / Viconia: `"con / tín đồ - Đức Bà Shar / Mẹ Bề Trên"`.
- **Lae'zel**: Xưng `"ta"` - gọi `"ngươi / istik (kẻ ngoại tộc)"`. Giữ `"Ch'k!"`, `"T'sk'va!"`.
- **Gale**: Lịch thiệp quý ông. Xưng `"tôi"` - gọi `"bạn / người bạn của tôi"`.
- **Karlach**: Hào sảng, bộc trực. Xưng `"tôi / bà chị này"` - gọi `"chiến hữu (soldier) / bạn hiền / cưng"`. Kẻ thù: `"tao - mày"`.
- **Wyll**: Hiệp nghĩa, chính trực. Thân thiện/Epilogue: `"tôi"` - `"bạn / ngài"`. Với cha: `"con - Cha"`. Đối đầu kẻ thù: `"ta - ngươi"`.
- **Halsin**: Điềm đạm. Thân thiện/Epilogue: `"tôi"` - `"bạn / người bạn trẻ"`.
- **Jaheira**: Sắc sảo. Thân thiện/Epilogue: `"tôi"` - `"bạn / nhóc (cub) / bạn trẻ"`. Đối đầu kẻ thù: `"ta - ngươi"`.
- **Minsc & Boo**: Hào sảng. Thân thiện/Epilogue: `"tôi / Minsc"` - `"bạn / bạn hiền"`. Quát kẻ thù: `"ta - ngươi"`.
- **Minthara**: Lạnh lùng quý tộc Drow. Xưng `"ta"` - gọi `"ngươi"`. Giữ `"iblith"`, `"jaluk"`.
- **Withers & Orpheus & Spaw/Glut**: Uy nghiêm cổ xưa. Xưng `"Ta"` - gọi `"ngươi / kẻ phàm trần"`.
- **The Emperor / Dream Visitor (Hoàng Đế / Người Bảo Hộ)**: Hợp tác/thuyết phục dùng nhất quán `"tôi - bạn"`; **chỉ chuyển `"ta - ngươi"` khi lật mặt/phản bội/thù địch** (`EmperorBetrayal`, nhánh con rối, `END_BrainBattle_Intro`). **Omeluum**: luôn `"tôi - bạn"`.
- **Raphael**: Quý ông Ác quỷ mê kịch. Xưng `"ta"` - gọi `"chú chuột nhỏ (little mouse) / bạn hiền / ngươi"`.
- **Mizora**: Kiêu kỳ. Xưng `"ta / chị đây"` - gọi `"cưng / ngươi / cún cưng (pup/pet)"`.
- **Auntie Ethel**: Giả hiền: xưng `"dì / dì Ethel"` - gọi `"cánh hoa nhỏ (petal) / cưng"`. Lộ mặt Hag: xưng `"ta / bà già này"` - gọi `"mày / ngươi / đồ ranh con"`.
- **Thần linh / Phục tùng**: Cấp dưới với `True Soul` xưng `"tôi / bề tôi"` - gọi `"Ngài Chân Hồn"`.

---

## 6. THƯ VIỆN THUẬT NGỮ CHUẨN (`BG3_Glossary_ThuVienChuan.json`)
Luôn luôn tra cứu và đồng bộ tuyệt đối với thư viện thuật ngữ v2 (mỗi mục một tên chuẩn; mục `priority: core` thắng mọi nguồn khác; không dùng các cách dịch trong `deprecatedVi`). Xem bảng lõi ở mục 0 của `quy_tac_dich_bg3_google_antigravity.md`. File:
`Hướng dẫn\BG3_Glossary_ThuVienChuan.json` (kèm bảng tra cứu Excel cho người chơi tại `Hướng dẫn\BG3_Tra_Cuu_Thuat_Ngu_Viet_Anh.xlsx`).
- 6 chỉ số: Sức Mạnh / Khéo Léo / Thể Chất / Trí Tuệ / Thông Thái / Sức Hút
- 12 lớp: Cuồng Chiến Sĩ, Thi Sĩ, Giáo Sĩ, Druid, Chiến Binh, Tu Sĩ, Hiệp Sĩ Thánh, Kiểm Lâm, Kẻ Trộm, Phù Thủy, Pháp Sư Khế Ước, Pháp Sư *(phân nhánh Thief -> **Siêu Trộm**, The Fiend -> **Ác Quỷ**, xuất thân Acolyte -> **Tín Đồ Tập Sự**)*
- Underdark -> **Thế Giới Ngầm** · Flaming Fist -> **Nắm Đấm Lửa** · Weave -> **Mạng Lưới Ma Pháp** · Shadowfell -> **Cõi Bóng Tối**
- Hiện đại hóa Hán Việt (Phase 7): tránh từ Hán Việt cổ/kiếm hiệp (`đa tạ, bằng hữu, huynh đệ, tỷ muội, đại nhân, thuộc hạ, sư phụ, linh dược, độc dược, mũ trụ, hộ phù, chủy thủ, trường kiếm, võ tăng, man binh, hắc phán quan...`) ➔ dùng tiếng Việt hiện đại tự nhiên theo thư viện chuẩn. Xem bảng 0.2 trong quy tắc dịch.
- `The Absolute` -> **Đấng Tuyệt Đối**
- `True Soul` -> **Chân Hồn**
- `Mind Flayer` -> **kẻ hút não** · `Illithid` -> **Illithid**
- `Tadpole / Illithid Tadpole` -> **Ấu Trùng Illithid** *(không dùng Nòng Nọc)*
- `Elder Brain / Netherbrain` -> **Não Chúa / Não Chúa Nether**
- `Ceremorphosis` -> **quá trình hóa illithid**
- `Grand Design` -> **Đại Kế Hoạch**
- `Harpers / Gondians / Ironhand` -> **Hội Hạc Cầm / Tín Đồ Gond / Bàn Tay Sắt**
- `Doppelganger / Owlbear / Redcap / Vampire Spawn` -> **Kẻ Biến Hình / Gấu Cú / Yêu Mũ Đỏ / Ma Cà Rồng Hạ Đẳng**
- `Smokepowder / Runepowder / Wild Shape` -> **Thuốc Nổ Khói / Thuốc Nổ Cổ Ngữ / Hóa Thân Hoang Dã**
- `Astral Prism` -> **Khối Lăng Kính Tinh Giới**
- `Netherstone` -> **Đá Nether**
- `Crown of Karsus` -> **Vương Miện Karsus**
- `Camp Supplies` -> **Lương Thực Cắm Trại**
- `Saving Throw` -> **Đổ Xúc Xắc Kháng Cự**
- `Death Saving Throw` -> **Đổ Xúc Xắc Cứu Mạng**
- `Thunder / Lightning / Radiant Damage` -> **Sát Thương Sấm / Sét / Thánh Quang**
- `8 Trường phái phép` -> **Hộ Thân, Triệu Hồi, Tiên Tri, Mê Hoặc, Bộc Phát, Ảo Ảnh, Tử Linh, Chuyển Hóa**
- `Attack Roll` -> **Đổ Xúc Xắc Tấn Công**
- `Advantage / Disadvantage` -> **Lợi Thế / Bất Lợi**
- `Short Rest / Long Rest` -> **Nghỉ Ngắn / Nghỉ Dài**
- `Hit Points` -> **Điểm Sinh Lực**
- `Initiative` -> **Quyền Chủ Động**
- `Prone / Surprised / Frightened` -> **Ngã Sấp / Bị Bất Ngờ / Hoảng Sợ**
- `Dazed / Stunned` -> **Hoa Mắt / Choáng Váng** *(TUYỆT ĐỐI không dịch trùng cả hai là Choáng Váng)*
- `Darkvision / Difficult Terrain / Find Familiar / Magic Missile` -> **Nhìn Trong Bóng Tối / Địa Hình Khó Đi / Triệu Hồi Thú Đồng Hành / Mũi Tên Ma Thuật**
- `Channel Divinity / Channel Oath / Non-Lethal` -> **Dẫn Truyền Thần Lực / Dẫn Truyền Lời Thề / Không Gây Chết Người**
- `Eldritch Blast / Agonising Blast / Repelling Blast` -> **Tia Huyền Bí / Tia Huyền Bí Thống Khổ / Tia Huyền Bí Đẩy Lùi**
- `Bestial Heart (Bear / Eagle / Elk / Tiger / Wolf Heart)` -> **Trái Tim Dã Thú (Trái tim gấu / đại bàng / nai sừng tấm / hổ / sói)** *(cấm Hán-Việt "Hổ tâm / Ưng tâm / Lang tâm" và không thêm "của / loài")* · `Aspect of the Beast` -> **Hiện Thân Dã Thú** *(bỏ "Khía cạnh dã thú")*
- `Passive Feature / Passive` -> **Kỹ Năng Nội Tại / Nội Tại** *(bỏ "Đặc tính bị động")* · `Ability Modifier / Modifier` -> **Hệ Số Điều Chỉnh** *(bỏ "Chỉ số điều chỉnh")*
- `Dash / Disengage / Hide / Help / Shove` -> **Bứt Tốc / Rút Lui / Ẩn Mình / Trợ Giúp / Xô Đẩy** *(tách biệt hành động `Hide` = **Ẩn Mình** với kỹ năng `Stealth` = **Ẩn Nấp**; đồng bộ từ vựng gốc bên trong `<LSTag>` với tên Tooltip)*
- `Steel Watch / Steel Watcher / Steel Watch Foundry` -> **Đội Cảnh Vệ Thép / Vệ Binh Thép / Xưởng Đúc Cảnh Vệ Thép** · `Waukeen's Rest` -> **Quán Trọ Waukeen** · `Heart of the Gate` -> **Trái Tim Cổng Thành** · `Shadow-Cursed Lands` -> **Vùng Đất Bị Nguyền Rủa Bởi Bóng Tối**
- **Tier-2 Địa danh & Lore khóa chuẩn:** `Feywild` -> giữ nguyên **Feywild** *(không dịch "Cõi Tiên" / "cõi tiên hoang")* · `Counting House` -> **Nhà Kho Bạc** · `Sorcerous Sundries` -> **Cửa Hàng Pháp Thuật Tạp Hóa** · `House of Healing` -> **Nhà Trị Liệu** · `House of Hope` -> **Ngôi Nhà Hy Vọng** · `House of Grief` -> **Ngôi Nhà Bi Thương** · `Blushing Mermaid` -> **Quán Nàng Tiên Cá Đỏ Mặt** · `Elfsong Tavern` -> **Quán Trọ Elfsong** · `Risen Road` -> **Con Đường Hồi Sinh** · `Adamantine Forge` -> **Lò Rèn Adamantine** · `Morphic Pool` -> **Hồ Biến Hình** · `Iron Throne` -> **Ngai Sắt** · `High Harper` -> **Thủ Lĩnh Hội Hạc Cầm** *(hoặc **Thủ Lĩnh Hạc Cầm**)* · `Orphic Hammer` -> **Búa Orphic** · `Dark Urge` -> **Bản Năng Hắc Ám**
- **Tier-3 Vật phẩm, Tổ chức & Chủng loài khóa chuẩn:** `Vampire Spawn / Vampire Ascendant` -> **Ma Cà Rồng Hạ Đẳng / Ma Cà Rồng Thăng Hoa** *(bỏ "ma cà rồng thứ cấp / huyết duệ / mầm mống / sinh dưỡng")* · `Necromancy of Thay` -> **Ma Thư Thay** · `Society of Brilliance` -> **Hội Trí Tuệ Rạng Ngời** · `Moonlantern` -> **Đèn Lồng Ánh Trăng** · `Spear of Night` -> **Ngọn Giáo Đêm Trường** · `Open Hand Temple` -> **Đền Bàn Tay Mở** · `Rosymorn Monastery` -> **Tu Viện Rosymorn** · `Netherstone` -> **Đá Nether** *(cấm viết lặp "Đá Netherstone")* · `Always Prepared / High Ground Rules` -> **luôn được chuẩn bị / quy tắc vị trí trên cao**
- **Tier-4 Địa danh, Tổ chức & Danh xưng khóa chuẩn:** `Baldur's Mouth` -> giữ nguyên **Baldur's Mouth** / **Nhật Báo Baldur's Mouth** *(bỏ "Miệng Baldur / Tiếng Nói Baldur / Ngôn Luận Baldur")* · `Sharess' Caress` -> giữ nguyên **Sharess' Caress** *(bỏ "Tiệm Vuốt Ve / Mơn Trớn / Hoan Lạc / Quẹt Xoa")* · `Cazador's Palace` -> **Dinh Thự Cazador** · `Masons' Guild` -> **Hội Thợ Xây** · `Waning Moon` -> **Quán Trăng Khuyết** *(bỏ "Trăng Tàn")* · `Blade of Avernus` -> **Lưỡi Kiếm Avernus** *(bỏ "Thanh Kiếm / Lưỡi Gươm")* · `High Hall` -> **Đại Sảnh** *(bỏ "Thượng Điện / Đại Điện")* · `Astral Sea` -> **Biển Tinh Giới** · `Circus of the Last Days` -> **Rạp Xiếc Những Ngày Cuối** · `Grand Mausoleum` -> **Đại Lăng Mộ** · `Order of the Gauntlet / Knights of the Shield / Emerald Enclave / Rite of Thorns / Material Plane` -> **Hội Thiết Quyền / Hội Hiệp Sĩ Khiên / Hội Ngọc Lục Bảo / Nghi Lễ Gai Nhọn / Cõi Vật Chất**
- `Multiattack / Contagion Poisoned / Hoots' Hooch / Brewer's Backwash` -> **Tấn công liên hoàn / Nhiễm độc dịch bệnh / Rượu cất của Hoots / Cặn rượu thợ ủ**

---

## 7. QUY TRÌNH HẬU KIỂM 6 BƯỚC (QUALITY GATE)
1. **Dịch cả dòng ngắn (`<= 15` ký tự)**: Tuyệt đối không bỏ sót từ đơn UI/hành động.
2. **Khớp 100% biến và thẻ**: Giữ đúng `<LSTag>`, `[1]`, `[GEN_...]`, `%s`, `{0}`.
3. **Đại từ `"bạn"` trong UI và `*...*`**: Không để lọt `"ngươi"` vào UI, mô tả vật phẩm, kỹ năng hoặc lời dẫn chuyện.
4. **Không sót chữ Hán hoặc nhãn `[TAG]` tiếng Anh**.
5. **Chống lặp từ vô nghĩa**.
6. **Định dạng XML chuẩn LSLib**: Khi xuất trực tiếp file XML, escape đúng `&amp;`, `&lt;`, `&gt;`, `&quot;`, `&apos;`.

---

## 8. CHUẨN HÓA THUẬT NGỮ BỔ SUNG & CHÍNH TẢ VIẾT HOA (VÒNG 7)

- **6 nhóm chiết xuất Giả kim (Alchemy Extracts) thống nhất 100% tiếng Việt dễ hiểu:** `Ashes` = **Tro / Tro tàn**, `Salts` = **Muối**, `Essence` = **Tinh chất**, `Suspension` = **Dung dịch** *(tuyệt đối bỏ từ Hán-Việt khó hiểu "Huyền phù")*, `Vitriol` = **Dịch axit** *(không để nguyên tiếng Anh "Vitriol")*, `Sublimate` = **Tinh chất tinh lọc** *(bỏ "Thăng hoa" trong tên chiết xuất)*.

- **13 loại Sát thương thống nhất 100% giữa dòng xúc xắc và mô tả kỹ năng/kháng:** `Fire` = **Lửa** *(cấm "sát thương hỏa")*, `Cold` = **Băng** *(bỏ "băng giá / lạnh / hàn" trong tên sát thương & kháng)*, `Lightning` = **Sét** *(bỏ "điện / lôi điện")*, `Thunder` = **Sấm** *(bỏ "sấm sét")*, `Acid` = **Axit**, `Poison` = **Độc** *(bỏ "độc tố" trong tên sát thương)*, `Radiant` = **Thánh Quang** *(bỏ "quang diệu / ánh sáng")*, `Necrotic` = **Hoại Tử**, `Psychic` = **Tâm Linh**, `Force` = **Lực Trường** *(bỏ đảo chữ "trường lực")*, `Slashing` = **Chém**, `Piercing` = **Đâm** *(bỏ "đâm xuyên / xuyên thấu / xuyên phá")*, `Bludgeoning` = **Đập** *(bỏ "đập bẹp / đập bầm / va đập")*.

- **8 Phân nhánh Giáo sĩ (`Domain`) thống nhất dùng `Quyền năng ...` (bỏ `Miền ...` dễ nhầm với địa lý):** `Life Domain` = **Quyền năng Sự Sống**, `Light Domain` = **Quyền năng Ánh Sáng**, `Trickery Domain` = **Quyền năng Đánh Lừa**, `Knowledge Domain` = **Quyền năng Tri Thức**, `Nature Domain` = **Quyền năng Tự Nhiên**, `Tempest Domain` = **Quyền năng Bão Tố**, `War Domain` = **Quyền năng Chiến Tranh**, `Death Domain` = **Quyền năng Tử Thần**. Viết tắt `WIS` = **Thông thái** *(không dùng "Khôn")*.

- **Chính tả viết hoa chuẩn tiếng Việt (Vòng 7):** TUYỆT ĐỐI không sao chép kiểu Title Case giữa câu của tiếng Anh. Giữa câu văn, **viết thường toàn bộ từ không phải danh từ riêng**: 6 chỉ số (*sức mạnh, khéo léo, thể chất, trí tuệ, thông thái, sức hút*), 18 kỹ năng (*nhanh tay, ẩn nấp, nhận thức, thuyết phục...*), 13 hệ sát thương (*lửa, băng, sét, sấm, axit, độc, thánh quang, hoại tử, tâm linh, lực trường, chém, đâm, đập*), đơn vị (*cấp, lượt, hiệp, lần*), cơ chế & trạng thái (*kiểm tra, lợi thế, bất lợi, hành động phụ, nghỉ dài, ô phép, ngã sấp, choáng váng, chế độ theo lượt...*) và lớp nhân vật tiếng Việt (*pháp sư, giáo sĩ, thi sĩ...*). Chỉ viết hoa **chữ cái đầu câu / tiêu đề độc lập** và **danh từ riêng thật sự** (tên nhân vật, thần linh, địa danh, phe phái, tổ chức, bảo vật như *Nắm Đấm Lửa, Tháp Trăng Mọc, Hội Hạc Cầm, Tháp Bí Thuật, Quyền năng Đánh Lừa*).


## 9. Cấu Trúc Đóng Gói 4 Thư Mục & Lồng Tiếng Người Dẫn Truyện Tiếng Việt (AI Voice-Over — Hoàn Tất 100% Toàn Game)
- **Cấu trúc 4 thư mục phân phối chuẩn:**
  - `Dịch 50\Data\`: Bản Việt hóa giữ nguyên thuật ngữ gốc Tiếng Anh (trang bị, kỹ năng, lớp nhân vật, chủng loài, chỉ số D&D, địa danh, thế lực, tên nhiệm vụ), không kèm âm thanh lồng tiếng.
  - `Dịch 100\Data\`: Bản Việt hóa toàn diện 100%, không kèm âm thanh lồng tiếng.
  - `Lồng tiếng\Data\`: Gói âm thanh lồng tiếng Việt độc lập cho Người Dẫn Truyện (chép đè vào thư mục gốc cài game khi người chơi muốn bật giọng đọc tiếng Việt).
  - `Hướng dẫn\`: Chứa quy tắc dịch thuật AI (`GEMINI.md`, `quy_tac_dich_bg3_google_antigravity.md`), thư viện chuẩn (`BG3_Glossary_ThuVienChuan.json`), bảng Excel tra cứu (`BG3_Tra_Cuu_Thuat_Ngu_Viet_Anh.xlsx`) và hướng dẫn cài đặt (`HUONG_DAN_CAI_DAT_NGUOI_CHOI.md`).
- **Phạm vi & Tệp triển khai trong `Lồng tiếng\Data\` (`7.631` tệp `.wem` / `9.448 / 9.448` MapKeys — 100%):**
  - Âm thanh Wwise Vorbis Mono 48 kHz (`-q 7`, chuẩn hóa `Active Speech RMS = -19,20 dB`, đỉnh `<= -2,00 dB`) đặt tại `Lồng tiếng\Data\Mods\Gustav\Localization\English\Soundbanks\vNARRATOR_*.wem` cùng bảng thời lượng `NARRATOR.lsf` (`9.448 / 9.448` MapKeys).
  - Đồng bộ thời gian hiển thị phụ đề & pha cắt cảnh trên **`1.757` tệp Timeline** (`419` `Gustav` + `1.329` `GustavDev` + `9` `Shared`) tại `Lồng tiếng\Data\Public\Gustav\Timeline\Generated\*.lsf`, `Lồng tiếng\Data\Public\GustavDev\Timeline\Generated\*.lsf`, và `Lồng tiếng\Data\Public\Shared\Timeline\Generated\*.lsf` (kéo dài `TLVoice.EndTime` kèm biên an toàn `+0,25s`).
- **Chuẩn nhịp ngắt dấu câu `1,5x` (Pause Aligner v3 — đếm âm tiết tiếng Việt):**
  - `. / ? / !` = `1,20s` | `...` = `1,17s` | `—` = `0,96s` | `:` = `0,84s` | `;` = `0,81s` | `,` = `0,66s` (lọc chống cắt âm tắc cuối `-p/-t/-c/-ch`, bỏ qua dấu `...` đầu câu, chuyển tiếp cosine fade `15ms`).
- **Quy tắc đồng bộ Phụ đề ⇄ Lồng tiếng:** Toàn bộ `632` nhóm dùng chung tệp `.wem` / `1.817` MapKeys phụ trong `NARRATOR.lsf` (`630` nhóm đang hoạt động / `1.815` UID phụ trong `01_Narrator_and_Player_Actions.loca`) được giữ đồng nhất 100% từng chữ với câu chuẩn đã lồng tiếng. Khi sửa bất kỳ câu dẫn truyện nào thuộc nhóm dùng chung `.wem`, phải cập nhật đồng bộ tất cả các UID cùng trỏ về `.wem` đó.
- **Khôi phục giọng gốc tiếng Anh (trong thư mục cài game):** Chỉ cần xóa **4** thư mục `Data\Mods\Gustav\Localization\English\Soundbanks`, `Data\Public\Gustav\Timeline`, `Data\Public\GustavDev\Timeline`, và `Data\Public\Shared\Timeline` (giữ nguyên `Data\Localization\Vietnamese`, `Data\Localization\language.lsx` và `Data\Public\Game\GUI`; tuyệt đối không xóa cả thư mục `Data\Localization`).
