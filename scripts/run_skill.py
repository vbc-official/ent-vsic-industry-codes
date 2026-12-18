#!/usr/bin/env python3
"""Python runner and input validator for ent-vsic-industry-codes."""

import argparse
import json
import sys
from pathlib import Path
from typing import Any, Dict, List

SKILL_SPEC: Dict[str, Any] = json.loads(r"""{
  "id": "006",
  "slug": "ent-vsic-industry-codes",
  "title": "Tra cứu và bổ sung mã ngành VSIC kinh doanh có điều kiện",
  "description": "Hỗ trợ tra cứu mã ngành kinh tế cấp 4 theo Hệ thống ngành kinh tế Việt Nam (VSIC 2018), nhận diện ngành nghề kinh doanh có điều kiện và lập hồ sơ bổ sung, thay đổi ngành nghề doanh nghiệp.",
  "category": "Pháp lý Doanh nghiệp & Đăng ký Kinh doanh",
  "language": "vi",
  "nd30Compliant": true,
  "inputsRequired": [
    {
      "field": "Mô tả hoạt động kinh doanh",
      "detail": "Mô tả cụ thể sản phẩm, dịch vụ hoặc mô hình kinh doanh thực tế doanh nghiệp dự định triển khai."
    },
    {
      "field": "Danh sách mã ngành hiện có",
      "detail": "Mã số doanh nghiệp hoặc danh mục ngành nghề hiện tại trên Cổng thông tin quốc gia."
    },
    {
      "field": "Cơ cấu sở hữu vốn",
      "detail": "Tỷ lệ vốn góp của nhà đầu tư nước ngoài (nếu có) để đối chiếu cam kết WTO và Nghị định 31/2021/NĐ-CP."
    },
    {
      "field": "Ngành nghề chính dự kiến",
      "detail": "Xác định có thay đổi ngành nghề kinh doanh chính hay chỉ bổ sung ngành phụ."
    }
  ],
  "workflowSteps": [
    {
      "stepTitle": "Ánh xạ hoạt động thực tế sang mã ngành VSIC cấp 4",
      "actions": [
        "Phân tách từng hoạt động kinh doanh thực tế và đối chiếu với bảng mã ngành cấp 4 tại Quyết định 27/2018/QĐ-TTg.",
        "Viết phần 'Chi tiết' cho các mã ngành tổng hợp (ví dụ: bán buôn chuyên doanh khác, hoạt động dịch vụ hỗ trợ kinh doanh khác) đảm bảo không vi phạm ngành nghề cấm."
      ]
    },
    {
      "stepTitle": "Sàng lọc điều kiện kinh doanh và tỷ lệ sở hữu nước ngoài",
      "actions": [
        "Đối chiếu mã ngành với Phụ lục IV Luật Đầu tư để xác định yêu cầu về giấy phép con, chứng chỉ hành nghề hoặc vốn pháp định.",
        "Nếu có vốn đầu tư nước ngoài, kiểm tra mã CPC tương ứng và điều kiện tiếp cận thị trường."
      ]
    },
    {
      "stepTitle": "Soạn thảo hồ sơ thông báo thay đổi ngành nghề",
      "actions": [
        "Lập Thông báo thay đổi nội dung đăng ký doanh nghiệp (mục bổ sung/sửa đổi ngành nghề).",
        "Soạn Biên bản họp và Quyết định của Chủ sở hữu / Hội đồng thành viên / Đại hội đồng cổ đông."
      ]
    },
    {
      "stepTitle": "Nộp hồ sơ trực tuyến và nhận Giấy xác nhận",
      "actions": [
        "Nộp hồ sơ qua Cổng thông tin quốc gia về đăng ký doanh nghiệp.",
        "Nhận Giấy xác nhận về việc thay đổi nội dung đăng ký doanh nghiệp (lưu ý ngành nghề không in trên Giấy chứng nhận ĐKDN mà cập nhật trên Cổng thông tin)."
      ]
    },
    {
      "stepTitle": "Hoàn thiện điều kiện trước khi hoạt động thực tế",
      "actions": [
        "Lập danh sách giấy phép con hoặc chứng chỉ hành nghề bắt buộc phải xin trước khi xuất hóa đơn doanh thu cho ngành nghề mới.",
        "Cập nhật mã ngành chính (nếu thay đổi) trên hệ thống thuế và thống kê."
      ]
    }
  ],
  "rules": [
    "Nguyên tắc ghi mã ngành: Phải ghi theo mã ngành cấp 4 trong Hệ thống ngành kinh tế Việt Nam; đối với ngành nghề đầu tư kinh doanh có điều kiện chưa có trong hệ thống mã ngành thì ghi theo quy định tại văn bản quy phạm pháp luật chuyên ngành.",
    "Thời hạn thông báo thay đổi: Trong vòng 10 ngày kể từ ngày có quyết định thay đổi, bổ sung ngành nghề kinh doanh.",
    "Ngành nghề có điều kiện chỉ được phép kinh doanh thực tế kể từ khi đáp ứng đủ điều kiện và được cấp giấy phép con (nếu pháp luật chuyên ngành yêu cầu)."
  ],
  "pitfalls": [
    "Ghi mã ngành cấp 3 hoặc cấp 5 thay vì mã ngành cấp 4 theo Quyết định 27/2018/QĐ-TTg.",
    "Bổ sung ngành nghề yêu cầu vốn pháp định (như kinh doanh bất động sản, lữ hành, bảo vệ, cho thuê lại lao động) nhưng vốn điều lệ công ty chưa đáp ứng hoặc không có chứng chỉ hành nghề.",
    "Xuất hóa đơn cho dịch vụ mới trước khi đăng ký bổ sung mã ngành hoặc trước khi có giấy phép con."
  ],
  "checklist": [
    "Bảng ánh xạ mã ngành VSIC cấp 4 kèm mô tả chi tiết hợp lệ.",
    "Báo cáo rà soát ngành nghề kinh doanh có điều kiện và giấy phép con đi kèm.",
    "Bộ hồ sơ thông báo thay đổi ngành nghề (Thông báo, Quyết định, Biên bản họp).",
    "Giấy xác nhận thay đổi nội dung đăng ký doanh nghiệp (sau khi nộp)."
  ]
}""")


def build_template() -> Dict[str, str]:
    """Create starter JSON keyed by every required field."""
    return {item["field"]: "" for item in SKILL_SPEC["inputsRequired"]}


def validate_payload(payload: Dict[str, Any]) -> Dict[str, Any]:
    """Validate input JSON against required fields."""
    missing: List[str] = []
    present: List[str] = []
    for item in SKILL_SPEC["inputsRequired"]:
        field = item["field"]
        val = payload.get(field)
        if val is None or (isinstance(val, str) and not val.strip()):
            missing.append(field)
        else:
            present.append(field)
    total = len(SKILL_SPEC["inputsRequired"])
    score = round((len(present) / total) * 100, 1) if total else 100.0
    return {
        "skill": SKILL_SPEC["slug"],
        "ready": len(missing) == 0,
        "readinessPercent": score,
        "presentFields": present,
        "missingFields": missing,
    }


def render_runbook(payload: Dict[str, Any]) -> str:
    """Render structured Markdown runbook from supplied inputs."""
    lines = [
        f"# Runbook: [{SKILL_SPEC['id']}] {SKILL_SPEC['title']}",
        f"- Category: {SKILL_SPEC['category']}",
        "",
        "## Provided Inputs",
    ]
    for item in SKILL_SPEC["inputsRequired"]:
        field = item["field"]
        lines.append(f"- **{field}**: {payload.get(field, '<missing>')}")
    lines.append("")
    lines.append("## Workflow Steps")
    for idx, step in enumerate(SKILL_SPEC["workflowSteps"], start=1):
        lines.append(f"{idx}. **{step['stepTitle']}**")
        for act in step["actions"]:
            lines.append(f"   - {act}")
    lines.append("")
    lines.append("## Checklist")
    for chk in SKILL_SPEC["checklist"]:
        lines.append(f"- [ ] {chk}")
    return "\n".join(lines)


def export_markdown_report(payload: Dict[str, Any], out_path: Path) -> None:
    """Write a complete Markdown audit and checklist report to disk."""
    validation = validate_payload(payload)
    sections = [
        render_runbook(payload),
        "",
        "## Readiness Assessment",
        f"- Ready: {validation['ready']}",
        f"- Readiness Score: {validation['readinessPercent']}%",
        f"- Missing Fields: {', '.join(validation['missingFields']) or 'None'}",
        "",
        "## Key Rules & Guardrails",
    ]
    for rule in SKILL_SPEC["rules"]:
        sections.append(f"- {rule}")
    sections.append("")
    sections.append("## Common Pitfalls")
    for pitfall in SKILL_SPEC["pitfalls"]:
        sections.append(f"- {pitfall}")
    out_path.write_text("\n".join(sections) + "\n", encoding="utf-8")


def main() -> int:
    parser = argparse.ArgumentParser(description=f"Runner for {SKILL_SPEC['slug']}")
    parser.add_argument("--info", action="store_true")
    parser.add_argument("--checklist", action="store_true")
    parser.add_argument("--template", metavar="FILE")
    parser.add_argument("--validate", metavar="FILE")
    parser.add_argument("--runbook", metavar="FILE")
    args = parser.parse_args()

    if args.template:
        out_path = Path(args.template)
        out_path.write_text(json.dumps(build_template(), indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
        print(f"Wrote starter input template to {out_path}")
        return 0
    if args.validate:
        data = json.loads(Path(args.validate).read_text(encoding="utf-8"))
        report = validate_payload(data)
        print(json.dumps(report, indent=2, ensure_ascii=False))
        return 0 if report["ready"] else 2
    if args.runbook:
        data = json.loads(Path(args.runbook).read_text(encoding="utf-8"))
        print(render_runbook(data))
        return 0
    if args.checklist:
        for idx, chk in enumerate(SKILL_SPEC["checklist"], start=1):
            print(f"{idx}. [ ] {chk}")
        return 0

    print(json.dumps({
        "id": SKILL_SPEC["id"],
        "slug": SKILL_SPEC["slug"],
        "title": SKILL_SPEC["title"],
        "category": SKILL_SPEC["category"],
        "requiredInputCount": len(SKILL_SPEC["inputsRequired"]),
        "workflowStepCount": len(SKILL_SPEC["workflowSteps"]),
    }, indent=2, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    sys.exit(main())
