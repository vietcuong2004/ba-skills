# Bộ skill BA — Từ yêu cầu đến tài liệu bàn giao

Bộ 11 skill hỗ trợ Business Analyst (BA) trong quá trình phát triển phần mềm: tìm hiểu nghiệp vụ hiện có, phân tích yêu cầu, thiết kế giải pháp, kiểm tra chất lượng và viết tài liệu bàn giao cho đội phát triển.

**Bắt đầu tại [Hướng dẫn cài skill cho Claude Code, Codex, Antigravity và kết nối JIRA, GitHub Issues/Projects](SETUP.md).**

Đầu vào có thể là yêu cầu trực tiếp từ người dùng, giải pháp sơ bộ, tài liệu hiện trạng hoặc một công việc trên hệ thống quản lý dự án. Tùy mức độ hoàn thiện của đầu vào, có thể sử dụng từng skill riêng lẻ hoặc một skill tổng hợp để thực hiện nhiều giai đoạn liên tiếp.

README này trình bày quy trình chung. Khi áp dụng, cung cấp bối cảnh, quy tắc nghiệp vụ, tiêu chuẩn chất lượng và cấu hình tích hợp của dự án đang làm.

## Thuật ngữ

| Thuật ngữ | Diễn giải |
|---|---|
| **BA** | **Business Analyst**, chuyên viên phân tích nghiệp vụ. BA làm rõ nhu cầu, phân tích hiện trạng và đặc tả giải pháp để bàn giao cho đội phát triển. |
| **SRS** | **Software Requirements Specification**, tài liệu đặc tả yêu cầu phần mềm. Trong bộ skill này, SRS trình bày mục đích, yêu cầu nghiệp vụ, giải pháp phần mềm và phạm vi ảnh hưởng, cùng yêu cầu hiệu năng và bảo mật. |
| **PBI** | **Product Backlog Item**, một hạng mục trong danh sách công việc của sản phẩm, ví dụ một tính năng, cải tiến hoặc lỗi cần sửa. Trong luồng GitHub của bộ skill, mỗi PBI được theo dõi bằng một GitHub Issue. |
| **Round** | Một đợt phát triển, tương tự **Sprint** trong Scrum. Mỗi Round gồm nhiều PBI được chọn để thực hiện trong đợt đó. Sản phẩm được phát triển dần qua nhiều Round liên tiếp. |
| **Sprint** | Một chu kỳ làm việc có thời lượng cố định trong Scrum. Khi dùng GitHub Projects, trường **Iteration** có thể dùng để theo dõi Round hoặc Sprint mà PBI được xếp vào. |
| **YCPT** | **Yêu cầu phát triển**. Đây là đầu vào để BA phân tích và có thể chuyển thành một hoặc nhiều PBI. |
| **GAP** | Khoảng cách giữa nhu cầu hoặc kết quả mong muốn và khả năng hiện tại của phần mềm. |
| **Acceptance Criteria** | **Tiêu chí chấp nhận**, các điều kiện cụ thể dùng để xác nhận một PBI đã đáp ứng yêu cầu. |

## Tổ chức YCPT và PBI trên GitHub

Khi quản lý YCPT và PBI trên GitHub, cấu hình mẫu là **một repository chứa Issues và hai GitHub Projects cùng chủ sở hữu với repository**. Liên kết cả hai Project với repository để mở từ tab **Projects**. Nhóm nhỏ có thể dùng một Project với hai view lọc theo nhãn `YCPT` và `PBI`. [Liên kết Project với repository](https://docs.github.com/en/issues/planning-and-tracking-with-projects/managing-your-project/adding-your-project-to-a-repository) · [Lọc các view trong Project](https://docs.github.com/en/issues/planning-and-tracking-with-projects/customizing-views-in-your-project/filtering-projects)

| Project | Dùng để theo dõi | Skill chính |
|---|---|---|
| **YCPT** | Các Issue yêu cầu phát triển, nội dung gốc, trao đổi làm rõ và trạng thái phân tích. | `ba-github-ycpt` đọc các YCPT đã làm rõ và chưa có giải pháp. |
| **BA-PBI** | Các Issue triển khai có SRS, người thực hiện, độ ưu tiên, tiến độ và Round trong trường `Iteration`. | `ba-insert-pbi` tạo PBI. `ba-update-pbi` và `ba-full-pbi` làm việc với PBI có sẵn theo mã hoặc URL Issue. |

Ví dụ, Issue YCPT `#42` có thể dẫn tới hai PBI `#51` và `#52` trong cùng repository. Hai PBI có thể vào hai Round khác nhau. BA theo dõi việc làm rõ và bàn giao ở **YCPT**, còn đội phát triển xem người thực hiện và tiến độ từng Round ở **BA-PBI**. [Thiết lập và vận hành hai Project](SETUP.md#5-thiết-lập-và-vận-hành-hai-project-ycpt-và-ba-pbi)

## Dùng với Codex, Antigravity và Claude Code

Bản gốc của 11 skill nằm trong `.agents/skills/` để Codex và Antigravity đọc trực tiếp. Script cài đặt chép bản đầy đủ vào `.claude/skills/` cho Claude Code.

| Công cụ | Thư mục công cụ tự đọc trong dự án | Ví dụ gọi skill |
|---|---|---|
| Codex | `.agents/skills/` | `$ba-write-srs Viết tài liệu bàn giao từ giải pháp đã duyệt.` |
| Antigravity | `.agents/skills/` | `/ba-write-srs Viết tài liệu bàn giao từ giải pháp đã duyệt.` |
| Claude Code | `.claude/skills/` | `/ba-write-srs Viết tài liệu bàn giao từ giải pháp đã duyệt.` |

Mở dự án đích và nhắn **“Cài skill https://github.com/vietcuong2004/ba-skills.git cho Claude vào dự án này”**. Thay **Claude** bằng **Codex** hoặc **Antigravity** tùy công cụ bạn muốn cài. Agent tải bộ skill và cài bản đầy đủ vào thư mục tương ứng của dự án đang mở. [Hướng dẫn cài đặt](SETUP.md#1-cài-skill-cho-agent)

Quy ước nhận diện skill theo dự án được mô tả trong tài liệu của [OpenAI Codex](https://learn.chatgpt.com/docs/build-skills), [Google Antigravity](https://antigravity.google/docs/skills/) và [Claude Code](https://code.claude.com/docs/en/skills).

## Danh sách skill

| STT | Skill | Giới thiệu | Đầu vào | Output chính |
|---|---|---|---|---|
| 1 | [ba-analyze-existing](.agents/skills/ba-analyze-existing/SKILL.md) | Tìm hiểu nghiệp vụ đang hoạt động thông qua source code; làm rõ màn hình, luồng xử lý, dữ liệu và quy tắc liên quan. | Yêu cầu cần tìm hiểu, phạm vi chức năng và source code dự án. | Tài liệu phân tích hiện trạng, có tham chiếu đến bằng chứng trong code. |
| 2 | [ba-solution-design](.agents/skills/ba-solution-design/SKILL.md) | Phân tích nhu cầu, đối chiếu hiện trạng, xác định GAP và đề xuất giải pháp nghiệp vụ. | Yêu cầu người dùng, hiện trạng và thiết kế liên quan nếu có. | Tài liệu giải pháp: phạm vi, luồng nghiệp vụ, quy tắc, các trường hợp cần đáp ứng và câu hỏi cần xác nhận. |
| 3 | [ba-quality-rules](.agents/skills/ba-quality-rules/SKILL.md) | Rà soát giải pháp và tài liệu theo bộ quy tắc chất lượng: hiển thị dữ liệu, nhập liệu, tìm kiếm, bộ lọc, thao tác và thông báo. | Giải pháp hoặc tài liệu cần kiểm tra; tiêu chuẩn và ngoại lệ của dự án. | Kết quả đối chiếu checklist, nội dung cần bổ sung và các ngoại lệ cần làm rõ. |
| 4 | [ba-write-srs](.agents/skills/ba-write-srs/SKILL.md) | Chuyển giải pháp đã đủ chi tiết thành tài liệu bàn giao có cấu trúc; hỗ trợ yêu cầu chức năng và báo cáo. | Giải pháp chi tiết, thông tin nghiệp vụ và thiết kế liên quan. | Tài liệu PBI/SRS; yêu cầu báo cáo có thêm file Excel đặc tả riêng theo mẫu skill. |
| 5 | [ba-srs-from-draft](.agents/skills/ba-srs-from-draft/SKILL.md) | Thực hiện chuỗi phân tích giải pháp → kiểm tra chất lượng → viết tài liệu từ một giải pháp sơ bộ. | Tên tính năng, vấn đề cần giải quyết, giải pháp sơ bộ, phạm vi và thiết kế nếu có. | Tài liệu bàn giao hoàn chỉnh; có thể tiếp tục tạo hoặc cập nhật PBI. |
| 6 | [ba-jira](.agents/skills/ba-jira/SKILL.md) | Lấy yêu cầu từ JIRA, cho chọn công việc cần phân tích và xây dựng giải pháp dự kiến. Có nhánh tiếp tục viết tài liệu, review và tạo PBI. | Kết nối JIRA, bộ lọc của dự án và mã công việc được chọn. | Danh sách yêu cầu, tài liệu giải pháp theo từng mã; có thể tiếp tục đến SRS và PBI. |
| 7 | [ba-insert-pbi](.agents/skills/ba-insert-pbi/SKILL.md) | Tạo GitHub Issue cho PBI mới và thêm vào GitHub Project từ thông tin và tài liệu đã chuẩn bị. | Tiêu đề, sprint; nội dung mô tả và các trường bổ sung khi cần. | ID PBI mới, link kiểm tra và kết quả tạo công việc. |
| 8 | [ba-update-pbi](.agents/skills/ba-update-pbi/SKILL.md) | Cập nhật phần mô tả của PBI đã tồn tại trên GitHub Issues. | ID PBI và nội dung mô tả mới hoặc tài liệu cần dùng. | Phần mô tả được cập nhật, link kiểm tra và kết quả thực hiện. |
| 9 | [ba-full-pbi](.agents/skills/ba-full-pbi/SKILL.md) | Hoàn thiện một PBI có sẵn: lấy nội dung → phân tích → viết tài liệu → review → đề nghị cập nhật lại PBI. | ID PBI có nội dung đủ để phân tích. | Tài liệu bàn giao hoàn chỉnh gắn với PBI và nội dung cập nhật sau khi xác nhận. |
| 10 | [ba-github-ycpt](.agents/skills/ba-github-ycpt/SKILL.md) | Lấy danh sách YCPT từ GitHub Projects để cập nhật tình hình và phân tích yêu cầu khi dự án chưa có Jira. | URL Project YCPT, tiêu chí lọc và mã Issue được chọn. | Giải pháp dự kiến và SRS. PBI được tạo sau khi xác nhận và có link về YCPT nguồn. |
| 11 | [misa-jira](.agents/skills/misa-jira/SKILL.md) | Đọc một issue Jira MISA và viết giải pháp sơ bộ khi được yêu cầu. | Mã hoặc URL issue. | Chi tiết issue hoặc bản đề xuất gồm **Khó khăn**, **Nhu cầu KH** và **Giải pháp sơ bộ**. |

## Chuẩn bị theo dự án

- **Bối cảnh nghiệp vụ:** mục tiêu, vấn đề hiện tại, người sử dụng và kết quả mong đợi.
- **Phạm vi:** chức năng, module, hệ thống và các bên liên quan.
- **Nguồn thông tin:** source code, tài liệu hiện trạng, yêu cầu khách hàng và thiết kế giao diện nếu có.
- **Tiêu chuẩn chất lượng:** quy tắc giao diện, nhập liệu, phân quyền, thông báo và các ngoại lệ đã thống nhất.
- **Nơi lưu tài liệu:** thư mục đầu ra, quy tắc đặt tên và cách quản lý phiên bản.
- **Tích hợp tùy chọn:** dùng [`.env.example`](.env.example) để cấu hình Jira, GitHub Projects và quy tắc chất lượng trong `.env` ở gốc dự án. Các thao tác GitHub dùng GitHub CLI (`gh`) đã xác thực.

Trước khi áp dụng vào dự án mới, điền cấu hình kết nối, bộ lọc, trường Jira và GitHub Project trong `.env` theo [file mẫu](.env.example). Cung cấp đường dẫn source code và nơi lưu kết quả trong prompt khi cần.

Các luồng tổng hợp dùng agent BA, BA Lead và công cụ gửi thông báo khi môi trường có hỗ trợ. Nếu thiếu agent chuyên trách, thực hiện lần lượt bước viết và bước rà soát, ghi rõ khi người viết tự rà soát. Nếu thiếu công cụ gửi, hiển thị thông báo bàn giao để BA chuyển cho người phụ trách phát triển.

## Cách gọi skill

Các prompt bên dưới dùng cú pháp `/tên-skill` của Claude Code và Antigravity. Trong Codex, thay phần đầu bằng `$tên-skill`. Thay phần nằm trong dấu `[...]` bằng thông tin thực tế.

Nếu công cụ chưa hỗ trợ gọi skill theo tên, có thể yêu cầu đọc file trực tiếp:

```text
Đọc .agents/skills/ba-analyze-existing/SKILL.md và thực hiện theo hướng dẫn.

Yêu cầu: [mô tả yêu cầu]
Bối cảnh dự án: [mục tiêu và người dùng]
Phạm vi: [module hoặc chức năng liên quan]
Nguồn thông tin: [source code hoặc tài liệu]
```

## Các bước tuần tự sử dụng

Luồng này phù hợp khi muốn xem xét kết quả ở từng giai đoạn. Dùng tài liệu đầu ra của bước trước làm đầu vào cho bước tiếp theo.

**Chọn một cách lấy yêu cầu ở bước 1.** Nếu đã có nội dung yêu cầu từ nguồn khác, bắt đầu ở bước 2. Sau bước 5, có thể kết thúc với tài liệu SRS, chọn bước 6 để tạo PBI mới hoặc chọn bước 7 để cập nhật PBI có sẵn.

| STT | Dùng skill nào | Prompt dùng skill đó như thế nào | Output là gì |
|---|---|---|---|
| 1a | [`misa-jira`](.agents/skills/misa-jira/SKILL.md) — đã có mã hoặc URL Jira MISA | Dùng `/misa-jira ASSET-5503` để đọc issue. Dùng `/misa-jira ASSET-5503 viết giải pháp sơ bộ` để soạn đề xuất. Có thể thay mã bằng URL issue. | Chi tiết issue hoặc đề xuất ba mục **1. Khó khăn**, **2. Nhu cầu KH**, **3. Giải pháp sơ bộ**. |
| 1b | `ba-jira` — cần lấy danh sách YCPT từ Jira | Dùng `/ba-jira` để lấy danh sách theo bộ lọc đã cấu hình và chọn mã cần phân tích. Chọn **không** khi được hỏi tạo PBI nếu muốn tiếp tục theo bảng này. | Danh sách yêu cầu và tài liệu giải pháp sơ bộ cho các mã được chọn. |
| 1c | `ba-github-ycpt` — cần lấy danh sách YCPT từ GitHub | `/ba-github-ycpt Lấy YCPT đã làm rõ, chưa có giải pháp từ [URL Project YCPT]. Chờ tôi chọn mã.`<br>Chọn **không** khi được hỏi tạo PBI nếu muốn tiếp tục theo bảng này. | Danh sách yêu cầu và tài liệu giải pháp sơ bộ cho các mã được chọn. |
| 2 | `ba-analyze-existing` | `/ba-analyze-existing Phân tích nghiệp vụ hiện có liên quan đến [yêu cầu hoặc tính năng]. Phạm vi: [module/chức năng]. Nguồn thông tin: [source code/tài liệu]. Làm rõ luồng người dùng, quy tắc, dữ liệu và các nhánh xử lý.` | Tài liệu hiện trạng và bằng chứng từ code; những điểm chưa tìm thấy được ghi rõ. |
| 3 | `ba-solution-design` | `/ba-solution-design Dựa trên [tài liệu hiện trạng], thiết kế giải pháp cho [yêu cầu]. Mục tiêu: [kết quả mong muốn]. Người dùng: [các vai trò]. Ràng buộc: [quy tắc cần tuân thủ]. Xác định GAP, phạm vi thay đổi, luồng mới và các trường hợp cần đáp ứng.` | Tài liệu giải pháp nghiệp vụ, quy tắc xử lý, phân quyền, các trường hợp biên và câu hỏi cần xác nhận. |
| 4 | `ba-quality-rules` | `/ba-quality-rules Rà soát [tài liệu giải pháp] theo các quy tắc áp dụng cho dự án. Đối chiếu hiển thị dữ liệu, nhập liệu, validate, thông báo, phân quyền và ảnh hưởng liên quan. Bổ sung phần còn thiếu, ghi rõ ngoại lệ và kết quả kiểm tra.` | Giải pháp được rà soát, nội dung bổ sung và kết quả checklist chất lượng. |
| 5 | `ba-write-srs` | `/ba-write-srs Viết tài liệu bàn giao cho [tính năng] từ [giải pháp đã kiểm tra]. Loại yêu cầu: [chức năng/báo cáo]. Thông tin nghiệp vụ: [tài liệu nguồn]. Thiết kế: [link hoặc chưa có]. Lưu tại [đường dẫn file SRS]. Hỏi lại những thông tin cần làm rõ.` | Tài liệu PBI/SRS hoàn chỉnh; với báo cáo có thêm file đặc tả báo cáo theo mẫu skill. |
| 6 | `ba-insert-pbi` — chưa có PBI | `/ba-insert-pbi Tạo PBI mới cho [tính năng]. Tiêu đề: [tiêu đề]. Sprint: [sprint]. Dùng [file SRS] làm nội dung mô tả. Thêm Issue vào GitHub Project đã cấu hình, gán sprint và độ ưu tiên và hiển thị preview trước khi tạo.` | Sau khi xác nhận: Issue mới trong Project, số Issue và link kiểm tra. |
| 7 | `ba-update-pbi` — đã có PBI | `/ba-update-pbi [owner/repo#number] Dùng nội dung [file SRS] để cập nhật phần mô tả. Hiển thị preview để tôi xác nhận trước khi ghi.` | Sau khi xác nhận: phần mô tả mới trên PBI đã chọn và link kiểm tra kết quả. |

Với `misa-jira`, có thể dừng sau khi đã có đề xuất ba mục. Nếu cần tài liệu bàn giao, dùng đề xuất làm đầu vào cho bước 2 hoặc chuyển thẳng sang luồng `ba-srs-from-draft` bên dưới.

Tài liệu bàn giao theo `ba-write-srs` có 4 mục chính: **Mục đích → Yêu cầu nghiệp vụ → Giải pháp phần mềm và chức năng/nghiệp vụ bị ảnh hưởng → Yêu cầu hiệu năng, bảo mật**. Phần giải pháp trình bày thiết kế, giải pháp sơ bộ, giải pháp chi tiết và ảnh hưởng.

## Các luồng tổng hợp

Chọn một luồng dưới đây khi đầu vào đã phù hợp và muốn thực hiện liên tiếp nhiều giai đoạn. Các skill phân tích, kiểm tra và viết tài liệu đã được gọi bên trong luồng.

| STT | Dùng skill nào | Prompt dùng skill đó như thế nào | Output là gì |
|---|---|---|---|
| 1 | `ba-srs-from-draft` — đã có giải pháp sơ bộ | `/ba-srs-from-draft Tính năng: [tên]. Vấn đề: [mô tả]. Mục tiêu: [kết quả mong muốn]. Giải pháp sơ bộ: [các ý chính]. Phạm vi: [module/chức năng]. Thiết kế: [link hoặc chưa có]. Hãy phân tích code, chi tiết hóa giải pháp, kiểm tra chất lượng và viết tài liệu bàn giao theo quy tắc của dự án.` | Chuỗi `ba-solution-design` → `ba-quality-rules` → `ba-write-srs`; tài liệu SRS hoàn chỉnh và lựa chọn tạo/cập nhật PBI hoặc chỉ giữ tài liệu. |
| 2 | `ba-full-pbi` — cần hoàn thiện PBI có sẵn | `/ba-full-pbi [owner/repo#number]` | Nội dung PBI được lấy về, phân tích, viết thành tài liệu và review; sau đó đề nghị cập nhật lại đúng PBI. |
| 3 | `ba-jira` — từ yêu cầu đến PBI | `/ba-jira`<br>Chọn các mã cần phân tích; chọn **có** khi được hỏi tạo PBI. Cung cấp thông tin còn thiếu và xác nhận tài liệu ở các bước tiếp theo. | Giải pháp theo từng yêu cầu → SRS được review → PBI mới sau khi xác nhận. |
| 4 | `ba-github-ycpt` — từ Project YCPT đến BA-PBI | `/ba-github-ycpt Phân tích YCPT ở [URL Project YCPT]. Nếu tôi duyệt tạo PBI, dùng [URL Project BA-PBI] và hỏi Round triển khai.` | Giải pháp và SRS theo từng YCPT, sau đó tạo Issue PBI trong BA-PBI có link về YCPT nguồn. |

`ba-write-srs` phù hợp khi giải pháp đã đủ chi tiết. `ba-srs-from-draft` phù hợp khi còn cần phát triển giải pháp sơ bộ. `ba-full-pbi` phù hợp khi đầu vào nằm trong một PBI đang được quản lý trên GitHub Issues.

## Kết quả và bàn giao

Lưu tài liệu theo thư mục và quy tắc đặt tên đã thống nhất cho dự án. Khi có nhiều yêu cầu, gắn tài liệu với mã công việc để thuận tiện theo dõi và cập nhật.

Trước khi bàn giao, kiểm tra rằng tài liệu làm rõ mục tiêu, phạm vi, luồng người dùng, quy tắc nghiệp vụ, dữ liệu, phân quyền, thông báo và ảnh hưởng liên quan. Các câu hỏi chưa có câu trả lời cần được ghi rõ để người phụ trách xác nhận.

Các bước tạo hoặc cập nhật PBI có preview và yêu cầu xác nhận trước khi ghi. `ba-update-pbi` thay thế toàn bộ phần mô tả trong `body` của GitHub Issue bằng nội dung mới. Với `ba-full-pbi`, khi đã có đủ mục “Mục đích” và “YC Nghiệp vụ”, luồng giữ nguyên hai mục đó và hoàn thiện phần giải pháp trước khi đề nghị cập nhật.

Một số luồng tham chiếu thêm `ba-technical-spec`, một skill ngoài bộ skill này. Khi cần sửa riêng Acceptance Criteria trên GitHub, xem hướng dẫn trong `ba-update-pbi`.
