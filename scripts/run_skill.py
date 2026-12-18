#!/usr/bin/env python3
"""Python runner and input validator for fnb-central-kitchen-commissary."""

import argparse
import json
import sys
from pathlib import Path
from typing import Any, Dict, List

SKILL_SPEC: Dict[str, Any] = json.loads(r"""{
  "id": "308",
  "slug": "fnb-central-kitchen-commissary",
  "title": "Thiết kế vận hành Bếp trung tâm (Central Kitchen) cấp hàng cho chuỗi",
  "description": "Lập kế hoạch thiết kế, tổ chức sản xuất, định giá chuyển giao nội bộ và điều phối logistics từ Bếp trung tâm (Central Kitchen / Commissary) đến các điểm bán lẻ trong chuỗi F&B nhằm chuẩn hóa chất lượng và tối ưu chi phí quy mô.",
  "category": "F&B, Nhà hàng, Khách sạn & Du lịch",
  "language": "vi",
  "nd30Compliant": false,
  "inputsRequired": [
    {
      "field": "Số lượng & vị trí điểm bán",
      "detail": "Số cửa hàng hiện tại và kế hoạch mở rộng trong 12-24 tháng tới, khoảng cách di chuyển từ bếp trung tâm."
    },
    {
      "field": "Danh mục bán thành phẩm (SKUs)",
      "detail": "Các loại nước dùng, sốt nền, thịt tẩm ướp, bánh, nguyên liệu sơ chế cần sản xuất tập trung."
    },
    {
      "field": "Công suất sản xuất mục tiêu",
      "detail": "Sản lượng trung bình và tối đa (kg, lít, phần) cần cung ứng mỗi ngày/tuần cho toàn hệ thống."
    },
    {
      "field": "Yêu cầu bảo quản & hạn dùng",
      "detail": "Dạng thành phẩm giao (tươi mát 0-4 độ C, cấp đông -18 độ C hay nhiệt độ thường) và thời hạn sử dụng."
    }
  ],
  "workflowSteps": [
    {
      "stepTitle": "Phân loại mức độ tập trung hóa (Centralization Scope)",
      "actions": [
        "Đánh giá từng nhóm món để quyết định: công đoạn nào làm ở Bếp trung tâm (nấu nước dùng, làm sốt, tẩm ướp, cắt thái) và công đoạn nào làm tại cửa hàng (nướng, chiên, trụng, trình bày).",
        "Đảm bảo sản phẩm sau khi vận chuyển và gia nhiệt lại tại cửa hàng vẫn giữ được tối thiểu 90-95% chất lượng như nấu tại chỗ."
      ]
    },
    {
      "stepTitle": "Hoạch định công suất, mặt bằng và dây chuyền thiết bị công nghiệp",
      "actions": [
        "Tính toán công suất thiết bị (nồi nấu cánh khuấy, máy hút chân không, tủ cấp đông nhanh Blast Chiller, kho lạnh) với hệ số dự phòng tăng trưởng 30-50%.",
        "Thiết kế mặt bằng 1 chiều quy mô công nghiệp: Khu nhập hàng -> Kho lạnh/khô -> Sơ chế -> Chế biến nhiệt -> Làm nguội nhanh -> Đóng gói dán nhãn -> Kho xuất hàng."
      ]
    },
    {
      "stepTitle": "Thiết lập chu trình Đặt hàng - Sản xuất - Giao nhận (Order-to-Delivery)",
      "actions": [
        "Quy định giờ chốt đơn (Cut-off Time) của các cửa hàng (ví dụ trước 16h00 hôm trước) để Bếp trung tâm tổng hợp kế hoạch sản xuất và xuất kho.",
        "Tổ chức tuyến xe giao hàng lạnh (hoặc thùng bảo ôn đạt chuẩn nhiệt độ) theo khung giờ cố định trước giờ mở cửa của các chi nhánh."
      ]
    },
    {
      "stepTitle": "Xây dựng cơ chế giá chuyển giao nội bộ (Transfer Price) và truy xuất lô",
      "actions": [
        "Tính giá thành sản xuất tại Bếp trung tâm (nguyên liệu + nhân công trực tiếp + khấu hao/điện nước phân bổ) và xác định giá chuyển giao về chi nhánh (tại giá vốn hoặc cộng % phí vận hành).",
        "Gắn mã lô sản xuất (Batch Code), ngày sản xuất và hạn sử dụng trên mọi túi/thùng hàng xuất đi để dễ dàng thu hồi nếu có sự cố."
      ]
    },
    {
      "stepTitle": "Kiểm soát chất lượng (QA/QC) và đo lường hiệu quả chuỗi",
      "actions": [
        "Thực hiện kiểm tra cảm quan, độ Brix/pH (nếu cần) và lưu mẫu từng lô sản xuất tại Bếp trung tâm.",
        "Đo lường tỷ lệ giao hàng đúng giờ đủ lượng (OTIF - On Time In Full) và tỷ lệ hàng lỗi trả về từ các chi nhánh."
      ]
    }
  ],
  "rules": [
    "Giá thành đơn vị Bếp trung tâm = (Chi phí NVL trực tiếp + Nhân công sản xuất + Chi phí chung phân bổ) / Tổng sản lượng thành phẩm đạt chuẩn.",
    "Chỉ số OTIF (On-Time In-Full) = (Số đơn giao đúng giờ và đủ số lượng / Tổng số đơn đặt hàng) x 100% (mục tiêu >= 98%).",
    "Quy tắc làm nguội an toàn thực phẩm (2-Stage Cooling): Giảm nhiệt độ thực phẩm nấu chín từ 60 độ C xuống 21 độ C trong vòng 2 giờ, và từ 21 độ C xuống dưới 5 độ C trong 4 giờ tiếp theo trước khi đóng gói."
  ],
  "pitfalls": [
    "Làm nguội thực phẩm chậm ở nhiệt độ phòng rồi mới cho vào tủ mát, tạo vùng nhiệt độ nguy hiểm (5-60 độ C) khiến vi khuẩn sinh sôi và đồ ăn nhanh bị chua.",
    "Không tách bạch P&L của Bếp trung tâm với các cửa hàng bán lẻ, dẫn đến không biết bếp trung tâm đang vận hành hiệu quả hay bị đội chi phí.",
    "Thiếu quy định giờ chốt đơn (Cut-off Time) khiến cửa hàng đặt hàng lắt nhắt, làm bếp trung tâm phải nấu bổ sung liên tục và tăng chi phí vận chuyển."
  ],
  "checklist": [
    "Bản mô tả mô hình vận hành Bếp trung tâm (Central Kitchen Operating Model) và sơ đồ phân luồng 1 chiều.",
    "Danh mục SKUs sản xuất tập trung kèm quy cách đóng gói, nhiệt độ bảo quản và hạn sử dụng.",
    "Quy trình Đặt hàng - Sản xuất - Giao nhận nội bộ và Mẫu phiếu xuất/nhập kho có mã lô.",
    "Bảng tính giá thành sản xuất và cơ chế giá chuyển giao nội bộ cho các chi nhánh."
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
