# Scoring and output templates

## Rubric (thang điểm 10)

Score each criterion from the answers actually given in the session. Cite the question number or moment that justifies each score.

| Tiêu chí | Trọng số | Điểm cao khi |
|---|---|---|
| Hiểu bài toán và phạm vi | 20% | Nêu rõ vấn đề, giới hạn, đóng góp; trả lời được "tại sao" |
| Nắm vững kỹ thuật và code | 35% | Giải thích đúng code của mình, trace được, nói đúng độ phức tạp, biết phương án thay thế |
| Đánh giá và kiểm chứng | 20% | Có số liệu/test, hiểu ý nghĩa và giới hạn của kết quả |
| Tư duy thực tế | 15% | Xử lý tình huống, nhận ra rủi ro (bảo mật, quy mô, dữ liệu) |
| Phong thái trả lời | 10% | Trả lời đúng trọng tâm, trung thực khi không biết, không vòng vo |

Total = weighted sum, rounded to 0.5. For English sessions, translate criterion names and every heading in the templates below; keep the header-block keys in English in both languages.

Scale guide: 9–10 xuất sắc, 8–8.5 giỏi, 7–7.5 khá, 5.5–6.5 trung bình, dưới 5.5 cần chuẩn bị lại.

Saying "em không biết" honestly is better than inventing an answer; reward honesty in "Phong thái" and only deduct in the knowledge criterion.

---

## Live-session evaluation template

```markdown
---
project: <absolute path of the project folder, / as separator>
date: <YYYY-MM-DD>
mode: live
language: <vi | en>
answered: <number of questions answered>
score: <x, or none if fewer than 3 answers>
weak_areas:
  - "<short weak area, in the session language>"
unanswered:
  - "<questions asked but not answered, only when stopped early>"
---

# Kết quả buổi bảo vệ thử — <Tên đồ án>

**Sinh viên:** <tên/vai trò nếu có> · **Loại đồ án:** <môn học / tốt nghiệp> · **Số câu hỏi:** <n>

## Điểm dự kiến: <x>/10
> Đây là điểm ước lượng để luyện tập, không phải dự đoán điểm thật.

| Tiêu chí | Điểm | Nhận xét ngắn (dẫn câu hỏi số mấy) |
|---|---|---|
| Hiểu bài toán và phạm vi | | |
| Nắm vững kỹ thuật và code | | |
| Đánh giá và kiểm chứng | | |
| Tư duy thực tế | | |
| Phong thái trả lời | | |

## Trả lời tốt
- Câu <n>: <vì sao tốt>

## Cần cải thiện
For each weak answer:
- **Câu <n> — <câu hỏi rút gọn>**
  - Em đã trả lời: <tóm tắt>
  - Vấn đề: <thiếu/sai ở đâu>
  - Ý chính nên có: <2–4 gạch đầu dòng>
  - Xem lại: `<file:dòng>` hoặc mục <x> trong báo cáo

## Điểm yếu của đồ án hội đồng thật dễ hỏi
1. <điểm yếu> → <cách sửa hoặc cách trả lời trung thực>

## Việc nên làm trước ngày bảo vệ
- [ ] <hành động cụ thể>
```

---

## Question set template

```markdown
# Bộ câu hỏi bảo vệ dự kiến — <Tên đồ án>

**Loại đồ án:** <…> · **Phạm vi hỏi:** <cả đồ án / phần của thành viên X>

Cách dùng: tự trả lời thành tiếng từng câu trước khi xem "Ý chính". Đừng học thuộc nguyên văn.

## Chủ tịch hội đồng
### 1. <Câu hỏi>  `Cơ bản | Vận dụng | Khó`
- **Vì sao hội đồng hỏi:** <claim/đoạn code/mục báo cáo cụ thể>
- **Ý chính cần có:** <gạch đầu dòng>

## Phản biện kỹ thuật
...

## Ứng dụng thực tế
...

## Điểm yếu cần chuẩn bị trước
1. **<Điểm yếu>** (`<file:dòng>` / mục <x>) → <sửa gì hoặc trả lời thế nào>
```
