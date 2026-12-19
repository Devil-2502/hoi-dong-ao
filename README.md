# Hội Đồng Ảo — Mock Project Defense Committee

**Tiếng Việt** · [English](#english)

Agent Skill giúp sinh viên **luyện bảo vệ đồ án** với một hội đồng ảo gồm 3 giám khảo. Khác với các bộ câu hỏi chung chung trên mạng, skill **đọc code, báo cáo và slide thật của bạn**, rồi hỏi đúng những chỗ một giảng viên sẽ mở ra hỏi: *"Em giải thích đoạn này ở dòng 72 xem?"*

![Minh họa một đoạn luyện vấn đáp trực tiếp với Hội Đồng Ảo](assets/demo.svg)

## Tính năng

- **Hai chế độ**
  - **Luyện trực tiếp:** hội đồng hỏi từng câu, hỏi xoáy theo câu trả lời của bạn, cuối buổi có phiếu chấm điểm và nhận xét.
  - **Bộ câu hỏi:** 15–25 câu dự kiến, mỗi câu có lý do hội đồng hỏi, ý chính cần trả lời và độ khó, kèm danh sách điểm yếu cần chuẩn bị trước.
- **Ba giám khảo với ba phong cách:** Chủ tịch hội đồng (mục tiêu, đóng góp), Phản biện kỹ thuật (code, thuật toán, kiểm thử), Ứng dụng thực tế (người dùng, mở rộng, triển khai).
- **Câu hỏi bám vào bằng chứng:** trích `file:dòng` hoặc cell notebook có thật, đối chiếu những gì báo cáo tuyên bố với những gì code làm được.
- **Đồ án nhóm:** hỏi riêng phần việc của từng thành viên, kèm vài câu về phần ghép nối với người khác, như hội đồng thật vẫn làm.
- **Nhiều loại đồ án:** web/backend, mobile, AI/thuật toán tìm kiếm, xử lý ảnh, phân tích dữ liệu/ML; đồ án môn học (giữa kỳ, cuối kỳ) và đồ án/khóa luận tốt nghiệp.
- **Theo dõi tiến bộ:** sau mỗi buổi luyện, phiếu chấm được lưu vào thư mục `.hoi-dong-ao/` trong project. Lần sau hội đồng đọc lại và hỏi đúng những phần lần trước em còn yếu.
- **Song ngữ:** mặc định tiếng Việt, tự chuyển sang tiếng Anh nếu bạn viết tiếng Anh.
- **Trung thực:** không bịa code, nói rõ khi thiếu tài liệu, điểm chỉ để luyện tập, không viết hộ báo cáo hay code.

## Cài đặt

**Claude Code** (cài cho mọi project):

```bash
git clone https://github.com/Devil-2502/hoi-dong-ao ~/.claude/skills/hoi-dong-ao
```

Hoặc chỉ cho một project: clone vào `.claude/skills/hoi-dong-ao` trong thư mục project.

**Ứng dụng Claude (claude.ai, desktop):** tải file `hoi-dong-ao.skill` ở mục [Releases](https://github.com/Devil-2502/hoi-dong-ao/releases), rồi tải lên trong phần quản lý Skills ở cài đặt (cần gói và tổ chức của bạn cho phép dùng Skills).

Script quét project chỉ cần **Python 3.8+**, không cần cài thêm thư viện.

## Cách dùng

Chỉ cần nói tự nhiên, ví dụ:

```text
Tuần sau mình bảo vệ đồ án cuối kỳ, project ở D:\do-an-web. Luyện vấn đáp với mình nhé.
```

```text
Đọc repo này và báo cáo PDF, cho mình bộ câu hỏi hội đồng có thể hỏi.
Đồ án nhóm 3 người, mình làm phần backend và database.
```

```text
Mock my capstone defense. The repo is ./thesis-app and the report is report.pdf.
```

Trong buổi luyện trực tiếp, gõ **"dừng"** (hoặc **"stop"**) bất cứ lúc nào để kết thúc và nhận phiếu chấm. Muốn luyện tiếp hôm khác thì chỉ cần nói "luyện tiếp đồ án …", hội đồng sẽ đọc phiếu chấm cũ.

## Ví dụ

Kết quả thật khi chạy skill, trong [`examples/`](examples/):

| Ví dụ | Loại đồ án | Chế độ | Ngôn ngữ |
|---|---|---|---|
| [Sokoban](examples/sokoban-bo-cau-hoi.md) | AI, tìm kiếm UCS/A* | Bộ câu hỏi | Tiếng Việt |
| [Todo API](examples/todo-api-bo-cau-hoi.md) | Web, đồ án nhóm | Bộ câu hỏi | Tiếng Việt |
| [Rent notebook](examples/rent-notebook-bo-cau-hoi.md) | Phân tích dữ liệu | Bộ câu hỏi | Tiếng Việt |
| [Grid A*](examples/grid-astar-defense-questions-en.md) | Thuật toán | Bộ câu hỏi | English |
| [Grid A*, luyện trực tiếp](examples/grid-astar-luyen-truc-tiep.md) | Thuật toán | Trực tiếp, dừng sớm | Tiếng Việt |

## Kiểm thử

Skill được kiểm thử trên 3 project mẫu trong `evals/fixtures/`, mỗi project cài sẵn một lỗi mà hội đồng thật sẽ bắt: API ghi file không có khóa trong khi README nói "xử lý đồng thời an toàn", A* đi chéo với heuristic Manhattan nhưng README nói "luôn tìm được đường ngắn nhất", notebook có R² lệch với báo cáo và chuẩn hóa dữ liệu trước khi chia train/test.

8 tình huống trong `evals/` kiểm tra: trích đúng file và dòng có thật, bắt được lỗi cài sẵn, đúng chế độ, đúng ngôn ngữ, dừng sớm không cho điểm, đọc lại phiếu chấm cũ đúng project, kể cả phiếu tiếng Anh. Kết quả trên bản 1.1.0 cuối cùng: đạt 29/29 tiêu chí. Lưu ý: tác giả tự chạy và tự chấm, biết trước lỗi cài sẵn, nên đây là tự kiểm tra chứ chưa phải đánh giá mù. Các tình huống viết theo định dạng của skill-creator, nên chạy lại được bằng `claude plugin eval .` nếu bạn có Claude Code.

Script quét project có unit test, chạy bằng:

```bash
python -m unittest discover tests
```

## Cấu trúc

```text
hoi-dong-ao/
├── SKILL.md                    # quy trình chính
├── references/
│   ├── examiners.md            # tính cách và cách hỏi của 3 giám khảo
│   ├── question-bank.md        # hướng hỏi theo từng loại đồ án
│   └── scoring.md              # thang điểm, mẫu phiếu chấm, mẫu bộ câu hỏi
├── scripts/
│   └── scan_project.py         # quét project: ngôn ngữ, file lõi, test, TODO, commit theo tác giả
├── examples/                   # kết quả mẫu
├── evals/                      # tình huống kiểm thử và 3 project mẫu
├── tests/                      # unit test cho script
├── assets/                     # ảnh minh họa trong README
├── .github/ISSUE_TEMPLATE/     # mẫu báo lỗi, góp câu hỏi
├── CHANGELOG.md
└── LICENSE
```

## Đóng góp

Mỗi trường, mỗi khoa có kiểu hỏi riêng. Nếu bạn biết những câu hội đồng hay hỏi cho một loại đồ án, hãy mở issue hoặc pull request để bổ sung vào `references/question-bank.md`.

## Giấy phép

[MIT](LICENSE) © 2026 Lê Trung Bảo

---

<a id="english"></a>

## English

An Agent Skill that lets students **rehearse their project defense** in front of a virtual three-member committee. Instead of generic question lists, it **reads your actual code, report and slides** and asks what a real examiner would ask after opening your repo: *"Walk me through what line 72 does."*

**Features**

- **Two modes**
  - **Live practice:** one question at a time, follow-ups based on your answers, and a score sheet with feedback at the end.
  - **Question set:** 15–25 expected questions, each with why it will be asked, key points to cover and difficulty, plus a list of weak points to prepare.
- **Three examiners:** Committee Chair (goals, contribution), Technical Reviewer (code, algorithms, testing), Practitioner (users, scaling, deployment).
- **Evidence-based questions:** cites real `file:line` locations or notebook cells and checks the report's claims against the code.
- **Group projects:** questions each member on their own part, plus a few questions on how it connects to the rest.
- **Project types:** web/backend, mobile, AI/search algorithms, computer vision, data analysis/ML; course projects and graduation theses.
- **Progress tracking:** each live session saves a score sheet in the project's `.hoi-dong-ao/` folder; the next session re-tests your weak areas.
- **Bilingual:** Vietnamese by default, switches to English (labels and headings included) when you write in English.
- **Tested:** 8 eval cases (author self-check, not blind) on 3 fixture projects with planted flaws; see `evals/` and [the English example](examples/grid-astar-defense-questions-en.md).

**Install**

- Claude Code: `git clone https://github.com/Devil-2502/hoi-dong-ao ~/.claude/skills/hoi-dong-ao`
- Claude apps: download `hoi-dong-ao.skill` from [Releases](https://github.com/Devil-2502/hoi-dong-ao/releases) and upload it where you manage Skills in settings (if your plan and organization allow Skills).

The scanner script needs only Python 3.8+ (standard library).

**Usage:** just ask, e.g. *"Mock my capstone defense. The repo is ./thesis-app and the report is report.pdf."* Type **"stop"** during a live session to finish and get your score sheet.

**License:** [MIT](LICENSE)
