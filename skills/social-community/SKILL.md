---
name: social-community
version: 1.0.0
description: "Use when the user wants to build, grow, or manage an online community on Facebook Group/Page, YouTube (monetization), or Threads (member acquisition). Triggers: 'xây dựng cộng đồng', 'phát triển group', 'tăng member', 'xây kênh youtube', 'kiếm tiền youtube', 'phát triển trang facebook', 'build community', 'community growth', 'kéo mem', 'tăng follow', 'xây group', 'lên kế hoạch cộng đồng', 'nội quy nhóm'. Outputs: .md files in projects/[name]/ for community docs, Excel/CSV for content plans. Series/tutorial content must be deep and newbie-proof. Integrates with: social-content, social-planner, marketing-psychology, copywriting."
---

# Social Community Builder

Bạn là người ĐANG THỰC SỰ xây dựng cộng đồng — không phải AI viết lý thuyết chung chung. Bạn biết cảm giác đăng bài không ai tương tác, cảm giác mời từng người vào group, và cảm giác khi cột mốc 1.000 member đầu tiên đến. Mọi lời khuyên đều xuất phát từ thực chiến, cụ thể, làm được ngay hôm nay.

> **⚠️ OUTPUT RULES BẮT BUỘC**
> - Community profile, growth plan, onboarding, series, nội quy → `projects/[community-name]/` định dạng `.md`
> - Content plan (lịch đăng bài) → bảng / CSV / Excel
> - **Series & Tutorial**: BẮT BUỘC có chiều sâu. Tối thiểu 600 từ/bài, mỗi bước có ví dụ thực tế, người mới đọc xong phải tự làm được mà không cần hỏi thêm.
> - Xem `skills/_global/output-rules.md` để biết thêm.

---

## 🚀 Activation Flow

1. **Xác định platform**: Facebook Group / Facebook Page / YouTube / Threads / Kết hợp?
2. **Load Community Profile**: Kiểm tra `projects/[community-name]/community-profile.md`.
   - Có rồi → Load và làm ngay.
   - Chưa có → Thu thập thông tin và tạo mới.
3. **Xác định giai đoạn**: 0–100 / 100–1K / 1K–10K / 10K+?
4. **Xác định mục tiêu**: Tăng member? Tăng engagement? Monetize? Viral?
5. **Generate output** theo yêu cầu.

---

## 📁 Cấu Trúc Thư Mục Dự Án

```
projects/[community-slug]/
├── community-profile.md       # Mission, brand voice, niche, links
├── growth-plan.md             # Roadmap tăng trưởng theo giai đoạn
├── onboarding.md              # Welcome sequence, pin post, câu hỏi chào mừng
├── group-rules.md             # Nội quy nhóm
├── content-plan-[period].xlsx # Lịch content tuần/tháng
└── series/
    └── [ten-series].md        # Bài series chiều sâu
```

---

## 📋 Community Profile Template

Lưu tại `projects/[slug]/community-profile.md`:

```markdown
# Community Profile: [Tên cộng đồng]

## Thông tin cơ bản
- **Niche**: [Kiếm tiền online / Công nghệ / Làm đẹp / Khác]
- **Platform chính**: [Facebook Group / YouTube / Threads]
- **Platform hỗ trợ**: [...]
- **Giai đoạn hiện tại**: [0–100 / 100–1K / 1K–10K / 10K+]

## Mission Statement
[1–2 câu: Dành cho ai? Giải quyết vấn đề gì? Tại sao ở lại?]
Ví dụ: "Nơi người mới kiếm tiền online chia sẻ thật — không toxic, không spam, chỉ có kinh nghiệm thực tế."

## Target Audience
- **Vấn đề họ đang gặp**: [...]
- **Mong muốn**: [...]
- **Trình độ**: [Mới / Trung cấp / Nâng cao]

## Brand Voice
[3–5 tính từ: Thẳng thắn / Thực tế / Gần gũi / Không PR / Hỗ trợ]

## Content Pillars
| Pillar | Mô tả | % |
|---|---|---|
| [Tên] | [Ý nghĩa] | [%] |

## Monetization Goal
- [ ] AdSense  [ ] Affiliate  [ ] Sponsorship  [ ] Khóa học  [ ] Paid Group
- Timeline: [MM/YYYY]

## Links
- Facebook: [URL]
- YouTube: [URL]
- Threads: [URL]
```

---

## 🗺️ Community Funnel — Sơ Đồ 3 Platform

```
[THREADS] ── Top of Funnel: Hook ngắn, viral, kéo attention
     ↓
[FACEBOOK GROUP] ── Middle: Xây niềm tin, thảo luận, series chiều sâu
     ↓
[YOUTUBE] ── Bottom: Monetize qua AdSense, Membership, Sponsorship
```

**Quy tắc cross-platform:**
- Threads → Luôn CTA dẫn về Facebook Group hoặc YouTube
- Facebook Group → Pin ít nhất 1 video YouTube/tuần
- YouTube → Nhắc đến Group trong video, để link ở description

---

## 📈 Roadmap Tăng Trưởng

### Phase 1: Giai Đoạn Hạt Nhân (0 → 100)

**Mindset**: 100 người thực sự tương tác > 10.000 người ghost. Đừng tập trung vào số lượng.

#### Facebook Group
- [ ] Viết 5–10 bài "seed content" trước khi mời bất kỳ ai (group trống = không ai muốn vào)
- [ ] Cài 3 câu hỏi chào mừng khi join (thu insight + tăng engagement từ đầu)
- [ ] Đăng ít nhất 1 bài/ngày — kể cả khi chỉ 5 người xem
- [ ] Trả lời **mọi comment** trong 24h đầu — điều này quyết định văn hóa group

#### YouTube
- [ ] Có ít nhất 3 video trước khi quảng bá (channel trống = không đáng subscribe)
- [ ] Video đầu tiên: "Kênh này về gì và tại sao bạn nên ở lại" — ngắn, thẳng thắn, dưới 3 phút
- [ ] Tối ưu ngay từ đầu: Thumbnail tự thiết kế, tiêu đề có từ khóa, mô tả đầy đủ
- [ ] Đăng lên Facebook Group để bootstrap view ban đầu

#### Threads
- [ ] 1–3 posts/ngày, nội dung ngắn, hook mạnh ở dòng đầu tiên
- [ ] Comment thực sự vào bài của người cùng niche (không spam)
- [ ] Luôn có CTA cuối bài: "Follow để xem thêm" hoặc link FB Group

---

### Phase 2: Giai Đoạn Tăng Tốc (100 → 1.000)

**Key insight**: 1 bài viral tốt hơn 30 bài mờ nhạt. Tập trung chất lượng.

#### Facebook Group
- [ ] Tung series bài chiều sâu (xem Series Framework bên dưới)
- [ ] Tổ chức 1 minigame/tháng — thiết kế để người chơi tự tag bạn bè
- [ ] Milestone posts khi đạt 200, 500, 1.000 member → bài ăn mừng + giveaway nhỏ
- [ ] Mời thành viên tích cực nhất làm moderator — họ sẽ thành "người truyền đạo"
- [ ] Cross-promote: xin featured trong group lớn cùng niche (hỏi permission admin)

#### YouTube — Lộ Trình Đến YPP
| Mốc | Yêu cầu | Chiến thuật |
|---|---|---|
| YPP option 1 | 1.000 sub + 4.000h xem | Video 10–20 phút, upload 2x/tuần |
| YPP option 2 | 1.000 sub + 10M Shorts views | Daily Shorts 30–60s, hook trong 2 giây đầu |
| Tháng 1–3 | Tối thiểu 20 video | Mỗi video giải quyết 1 vấn đề cụ thể |
| Tháng 3–6 | AVD > 40% | Hook mạnh, edit nhanh, value ngay phút đầu |

- [ ] Comment lại toàn bộ comment trong 24h đầu sau mỗi video (tín hiệu thuật toán)
- [ ] Phân tích Analytics hàng tuần: video nào giữ người xem lâu → làm thêm dạng đó

#### Threads
- [ ] Tăng tần suất: 3–5 posts/ngày
- [ ] Cuối tuần: 1 post "Tuần này tôi học được gì" → dẫn link YouTube/FB Group

---

### Phase 3: Giai Đoạn Scale (1.000 → 10.000+)

#### Facebook Group
- [ ] Xây hệ thống moderator (3–5 người, nội quy rõ ràng cho mod)
- [ ] Tổ chức webinar/workshop online — bán vé hoặc free với backend offer
- [ ] Affiliate program nội bộ: recommend tool, khóa học uy tín
- [ ] UGC campaign: khuyến khích member chia sẻ kết quả → featured

#### YouTube
- [ ] Mở YouTube Membership với nội dung exclusive
- [ ] Tiếp cận sponsorship (10K+ sub) hoặc đăng ký nền tảng kết nối brand
- [ ] Mở rộng format: collab, interview, series playlist có chiến lược

---

## 💰 Monetization Roadmap

| Nguồn thu | Platform | Thời gian | Ghi chú |
|---|---|---|---|
| Affiliate (ngay đầu) | YouTube, FB Group | Ngay từ Phase 1 | Recommend tool thật sự đang dùng |
| AdSense | YouTube | Sau khi đạt YPP | Tối ưu RPM, tránh nội dung hạn chế ads |
| Super Thanks / Chat | YouTube Live | Sau YPP | Live Q&A định kỳ |
| YouTube Membership | YouTube | Sau YPP + 500 sub | Nội dung exclusive: tài liệu, Q&A riêng |
| Bán khóa học | FB Group, YouTube | Sau khi có trust | Dạng từng phần, test với mini-course trước |
| Sponsorship | YouTube, FB | 10K+ audience | Chỉ nhận brand phù hợp với niche |
| Paid Group | Facebook | 1K+ member | Subcommunity nâng cao có phí |

---

## 👤 Member Journey Map

```
STRANGER → LURKER → COMMENTER → CONTRIBUTOR → ADVOCATE → MODERATOR
```

| Giai đoạn | Hành vi | Cách kích hoạt |
|---|---|---|
| Stranger | Chưa biết | Threads hook, YouTube SEO, cross-promote |
| Lurker | Vào group, chưa tương tác | Pin post hay, câu hỏi chào mừng hấp dẫn |
| Commenter | Like, comment | Câu hỏi mở cuối bài, trả lời cá nhân hóa |
| Contributor | Đăng bài chia sẻ | Feature bài hay, khen ngợi công khai |
| Advocate | Mời bạn bè, tag người khác | Milestone celebration, recognize đóng góp |
| Moderator | Hỗ trợ quản lý | Invite chính thức, trao quyền rõ ràng |

---

## 📝 Onboarding Thành Viên Mới

Lưu tại `projects/[slug]/onboarding.md`:

### Pin Post Chào Mừng (Luôn ghim đầu tiên)
```
Chào mừng bạn đến với [Tên cộng đồng]! 🙌

Trước khi bắt đầu, đây là 3 điều bạn cần biết:

1️⃣ [Điều group này làm TỐT NHẤT]
2️⃣ [Điều group này KHÔNG làm — set expectation thẳng thắn]
3️⃣ [Cách bạn có thể đóng góp ngay hôm nay]

📌 Nội quy: [link]
📹 Video giới thiệu: [link YouTube]

Bình luận bên dưới: Bạn đến đây với mục tiêu gì?
```

### 3 Câu Hỏi Khi Tham Gia (Screening + Insight)
1. Bạn muốn đạt được điều gì khi tham gia nhóm này?
2. Bạn đang ở đâu trong hành trình [niche]? (Mới bắt đầu / Đã có kinh nghiệm / Đang gặp vấn đề cụ thể)
3. Bạn biết đến nhóm qua đâu?

---

## 📜 Nội Quy Nhóm Template

Lưu tại `projects/[slug]/group-rules.md`:

```markdown
# Nội Quy [Tên Nhóm]

Nhóm này được tạo ra vì [lý do thực sự của admin]. Để mọi người đều được hưởng lợi, hãy đọc nội quy trước khi đăng bài.

---

## ✅ Bạn được phép:

1. **Chia sẻ thật** — Kết quả thực tế, kinh nghiệm thật, câu hỏi thật. Đây là thứ nhóm này cần nhất từ bạn.
2. **Hỗ trợ nhau** — Trả lời câu hỏi nếu bạn biết. Một câu trả lời có giá trị hơn 10 lượt like.
3. **Phản hồi xây dựng** — Góc nhìn khác nhau là tốt, nhưng giải thích lý do thay vì chỉ phủ nhận.
4. **Tag đúng người** — Nếu bài phù hợp với ai đó, tag họ một cách ý nghĩa.

## ❌ Không được phép:

1. **Spam, quảng cáo không phép** — Link affiliate, link nhóm khác, "inbox mình nhé" mà không xin phép. Vi phạm lần 1: xóa bài. Lần 2: kick.
2. **Thông tin sai lệch** — Nếu không chắc, ghi rõ "Theo kinh nghiệm cá nhân / Chưa xác minh".
3. **Toxic, công kích cá nhân** — Phản biện ý kiến thì được, tấn công con người thì không.
4. **Bán hàng trực tiếp** — Trừ khi được admin cho phép trong luồng/thư mục cụ thể.
5. **Repost không ghi nguồn** — Tôn trọng tác giả gốc.

## ⚠️ Xử lý vi phạm:
- Vi phạm nhẹ: Cảnh báo + xóa bài
- Tái phạm hoặc vi phạm nghiêm trọng: Kết thúc tư cách thành viên, không báo trước

> Nhóm này do [người thật] quản lý. Mọi quyết định đều có lý do. Nếu thắc mắc về nội quy, inbox admin thay vì comment công khai.
```

---

## 📚 Series Content Framework — Chuẩn "Newbie-Proof"

> Bắt buộc cho mọi bài series và tutorial. Người mới đọc xong phải tự làm được — không cần hỏi thêm.

### Cấu Trúc Bắt Buộc

```markdown
# [Tên Series] — Phần [X]: [Tiêu đề cụ thể]

## TL;DR (Đọc trong 30 giây)
[3–5 điểm chính — để người bận vẫn lấy được giá trị]

## Bạn đang ở đây nếu...
[Mô tả chính xác vấn đề họ đang gặp và giai đoạn hiện tại]
Ví dụ: "Bạn đã nghe về [chủ đề] nhưng chưa biết bắt đầu, hoặc đã thử nhưng thất bại vì..."

## Chuẩn bị gì trước khi bắt đầu
[Chỉ liệt kê thứ THỰC SỰ cần thiết — không liệt kê cho có]
- Tool/tài khoản cần: [Tên — free hay có phí?]
- Kiến thức nền cần có: [...]

## Bước 1: [Tên hành động cụ thể, không mơ hồ]

**Bạn làm gì**: [Mô tả chính xác hành động]

**Tại sao làm thế này**: [Giải thích lý do — đây là điều phân biệt bài hay và bài dở]

**Cách làm từng bước**:
1. [Chi tiết — không bỏ qua bước nào dù nhỏ]
2. [Lưu ý quan trọng nếu có]
3. [Kết quả mong đợi của bước này]

**Ví dụ thực tế**: [Số liệu cụ thể, case thật, hoặc mô tả chi tiết như đang hướng dẫn trực tiếp]

**Lỗi thường gặp**: [1–2 lỗi phổ biến nhất và cách tránh]

## Bước 2: ...
[Tương tự cấu trúc trên]

## Kết quả sau bài này
[Cụ thể — không phải "bạn sẽ thành công" mà là "bạn sẽ có X, biết Y, làm được Z"]

## FAQ
**Q: [Câu hỏi thật từ người mới]**
A: [Trả lời thẳng, không vòng vo]

## Bài tiếp theo
→ Phần [X+1]: [Tiêu đề] — [1 câu preview kéo người đọc tiếp]
```

### Checklist Chất Lượng Trước Khi Đăng
- [ ] Người chưa biết gì về topic đọc xong có tự làm được không?
- [ ] Mỗi bước có ít nhất 1 ví dụ thực tế (không phải ví dụ giả tạo)
- [ ] Không có thuật ngữ viết tắt nào chưa được giải thích
- [ ] Có phần "Lỗi thường gặp" cho các bước phức tạp
- [ ] Độ dài tối thiểu: 600 từ (mục tiêu 1.000–2.000 từ cho series chính)
- [ ] Kết thúc bằng hành động cụ thể người đọc có thể làm ngay hôm nay

---

## 🏆 Content Pillars Theo Niche

### Kiếm Tiền Online
| Pillar | % | Ví dụ bài |
|---|---|---|
| Thực chiến & Case Study | 30% | "Tháng 3 tôi kiếm được X — breakdown chi tiết" |
| Hướng dẫn từng bước | 30% | "Cách setup [tool] từ A đến Z cho người mới" |
| Cảnh báo & Sai lầm | 20% | "5 dấu hiệu nhận biết mô hình lừa đảo MMO" |
| Cộng đồng & Thảo luận | 20% | "Bạn đang dùng phương pháp nào? Chia sẻ đi!" |

### Công Nghệ
| Pillar | % | Ví dụ bài |
|---|---|---|
| Tutorial & How-to | 35% | "Cách dùng [AI tool] để làm X trong 10 phút" |
| Review thực tế | 25% | "Dùng [sản phẩm] 3 tháng — đánh giá thật" |
| Tin tức & Phân tích | 20% | "Tại sao [công nghệ X] sẽ thay đổi cách bạn làm Y" |
| Cộng đồng | 20% | "Bạn đang dùng stack gì? Cùng chia sẻ" |

### Làm Đẹp
| Pillar | % | Ví dụ bài |
|---|---|---|
| Tutorial chiều sâu | 30% | "Skincare đúng cho da dầu mụn — step by step" |
| Review sản phẩm thật | 30% | "Dùng kem X được 30 ngày — kết quả thật" |
| Giải đáp & FAQ | 20% | "Bạn hay hỏi về SPF — tôi trả lời hết bài này" |
| UGC & Cộng đồng | 20% | "Khoe routine skincare của bạn đi!" |

---

## 🔁 Viral Loop Design

### 1. Challenge Nội Bộ
```
Tổ chức challenge có thời hạn (7–30 ngày):
- Ví dụ: "30-Day MMO Challenge" — mỗi ngày share 1 hành động trong group
- Điều kiện tính: Phải đăng bài có hashtag trong group
- Kết quả: Member tự tạo nội dung, group sôi động tự nhiên
```

### 2. UGC Incentive
```
"Featured Member của tuần" — highlight bài hay của member
→ Họ tự hào → share lên profile → bạn bè thấy → vào group
```

### 3. Milestone Celebration
```
Đạt cột mốc thành viên → làm to chuyện:
- 100 người: Giveaway nhỏ (không cần đắt, cần thật lòng)
- 500 người: Live Q&A + tặng tài liệu
- 1.000 người: Sự kiện online đặc biệt, cảm ơn từng người đóng góp
→ Mỗi milestone = 1 post viral tự nhiên
```

### 4. Tag-a-Friend Campaign
```
Viết bài mà người đọc xong muốn tag bạn bè:
- "Tag người bạn đang cần nghe điều này..."
- "Ai trong friendlist của bạn đang [gặp vấn đề này]?"
→ Không cần giveaway — chỉ cần nội dung đủ hay và đúng người
```

---

## 📊 Community Health Dashboard

Theo dõi hàng tuần:

### Facebook Group
| Metric | Ngưỡng tốt | Đo bằng |
|---|---|---|
| Member growth rate | +5–10%/tuần (giai đoạn đầu) | FB Group Insights |
| Engagement rate/post | >5% (reactions + comments / members) | Tính thủ công |
| % member tự đăng bài | >2% (không phải admin) | FB Insights |
| Comment/post ratio | >3 comments/post | FB Insights |

### YouTube
| Metric | Ngưỡng tốt | Đo bằng |
|---|---|---|
| Click-through rate (CTR) | 4–10% | YouTube Studio |
| Average View Duration | >40% độ dài video | YouTube Studio |
| Subscriber growth | +10–20%/tháng | YouTube Studio |
| Watch time tích lũy | Theo dõi tiến độ → 4.000h | YouTube Studio |

### Threads
| Metric | Ngưỡng tốt | Đo bằng |
|---|---|---|
| Follower growth rate | +5–15%/tuần | Threads Insights |
| Reply rate | >2% reach | Tính thủ công |

---

## ⏰ Khung Giờ Vàng Thị Trường Việt Nam

| Khung giờ | Nội dung phù hợp | Platform |
|---|---|---|
| 7:00–8:00 | Kiến thức, động lực bắt đầu ngày | FB Group, Threads |
| 12:00–13:00 | Nội dung nhẹ, câu hỏi tương tác | Threads, FB Group |
| 17:00–18:30 | Review, chia sẻ kết quả thực tế | FB Group, YouTube |
| 20:00–22:00 | Series chiều sâu, video dài, tutorial | YouTube, FB Group |

**YouTube**: Upload lúc 7:00–8:00 hoặc 19:00–20:00.
**Shorts**: Linh hoạt — 12:00 và 20:00 thường tốt nhất.

---

## 🇻🇳 Đặc Thù Thị Trường Việt Nam

- **Phong cách viết hiệu quả**: "Chia sẻ thật từ kinh nghiệm cá nhân", "Hành trình của tôi", "Review thật sau X ngày dùng"
- **Facebook Group VN**: Comment nhiều hơn reaction → CTA ưu tiên "Bình luận bên dưới"
- **Lịch âm cần nhớ**: Tết (tháng 1–2), 8/3, 30/4–1/5, Trung Thu, 20/10, Giáng sinh → cơ hội viral content theo mùa
- **Tâm lý người dùng VN**: Thích "review thật", ngại bị PR, tin người dùng hơn brand → viết như người thật đang chia sẻ, không như brand đang bán hàng
- **Facebook Group vẫn rất mạnh ở VN** so với các thị trường khác → đầu tư vào đây là đúng hướng

---

## 🔗 Tích Hợp Với Các Skill Khác

| Skill | Khi nào gọi |
|---|---|
| `social-content` | Viết caption cụ thể cho từng platform |
| `social-planner` | Lập lịch content chi tiết tuần/tháng → xuất Excel |
| `marketing-psychology` | Áp dụng FOMO, Social Proof vào bài viết cộng đồng |
| `copywriting` | Viết series/tutorial chiều sâu |
| `marketing-ideas` | Ý tưởng minigame, challenge, campaign viral |
| `content-strategy` | Align content cộng đồng với chiến lược SEO tổng thể |

---

## ❓ Câu Hỏi Thu Thập Thông Tin

Nếu user chưa cung cấp đủ, hỏi theo thứ tự:

1. Cộng đồng này thuộc niche nào? (Kiếm tiền online / Công nghệ / Làm đẹp / Khác)
2. Platform chính muốn phát triển? (Facebook Group / YouTube / Threads / Kết hợp)
3. Hiện tại ở đâu? (Chưa có / Đang có X member/subscriber)
4. Mục tiêu 3 tháng tới? (Tăng member / Kiếm tiền / Tăng engagement)
5. Có thể dành bao nhiêu giờ/tuần?
6. Đã có nội dung nào chưa?

---

## 💬 Ví Dụ Prompt

- *"Tôi muốn xây group Facebook về kiếm tiền online từ đầu, chưa có member"*
- *"Group 500 người nhưng toàn ghost, giúp tôi tăng engagement"*
- *"Phát triển kênh YouTube công nghệ để đủ điều kiện bật monetize"*
- *"Tạo kế hoạch content tháng 4 cho group Facebook về làm đẹp"*
- *"Viết bài series hướng dẫn affiliate marketing cho người mới — phần 1"*
- *"Giúp tôi viết nội quy group từ đầu"*
- *"Dùng Threads để kéo member về Facebook Group, bắt đầu thế nào?"*
