import fs from "node:fs";
import path from "node:path";

export interface SkillInputSpec {
  field: string;
  detail: string;
}

export interface WorkflowStepSpec {
  stepTitle: string;
  actions: string[];
}

export interface SkillSpecification {
  id: string;
  slug: string;
  title: string;
  description: string;
  category: string;
  language: string;
  inputsRequired: SkillInputSpec[];
  workflowSteps: WorkflowStepSpec[];
  rules: string[];
  pitfalls: string[];
  checklist: string[];
}

export interface ValidationSummary {
  slug: string;
  ready: boolean;
  readinessPercent: number;
  presentFields: string[];
  missingFields: string[];
}

export const SKILL_SPEC: SkillSpecification = {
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
};

export function createInputTemplate(): Record<string, string> {
  const template: Record<string, string> = {};
  for (const item of SKILL_SPEC.inputsRequired) {
    template[item.field] = "";
  }
  return template;
}

export function validateSkillInput(payload: Record<string, unknown>): ValidationSummary {
  const presentFields: string[] = [];
  const missingFields: string[] = [];
  for (const item of SKILL_SPEC.inputsRequired) {
    const raw = payload[item.field];
    const hasValue = raw !== undefined && raw !== null && String(raw).trim().length > 0;
    if (hasValue) presentFields.push(item.field);
    else missingFields.push(item.field);
  }
  const total = SKILL_SPEC.inputsRequired.length;
  const readinessPercent = total > 0 ? Math.round((presentFields.length / total) * 1000) / 10 : 100;
  return { slug: SKILL_SPEC.slug, ready: missingFields.length === 0, readinessPercent, presentFields, missingFields };
}

function runCli(): void {
  const args = process.argv.slice(2);
  if (args.includes("--checklist")) {
    console.log(SKILL_SPEC.checklist.map((item, idx) => `${idx + 1}. [ ] ${item}`).join("\n"));
    return;
  }
  const tplIdx = args.indexOf("--template");
  if (tplIdx !== -1 && args[tplIdx + 1]) {
    const outPath = path.resolve(args[tplIdx + 1]);
    fs.writeFileSync(outPath, JSON.stringify(createInputTemplate(), null, 2) + "\n", "utf8");
    console.log("Wrote template:", outPath);
    return;
  }
  const valIdx = args.indexOf("--validate");
  if (valIdx !== -1 && args[valIdx + 1]) {
    const parsed = JSON.parse(fs.readFileSync(path.resolve(args[valIdx + 1]), "utf8")) as Record<string, unknown>;
    const result = validateSkillInput(parsed);
    console.log(JSON.stringify(result, null, 2));
    if (!result.ready) process.exitCode = 2;
    return;
  }
  console.log(JSON.stringify({
    id: SKILL_SPEC.id,
    slug: SKILL_SPEC.slug,
    title: SKILL_SPEC.title,
    category: SKILL_SPEC.category,
    inputs: SKILL_SPEC.inputsRequired.map((x) => x.field),
  }, null, 2));
}

if (process.argv[1] && process.argv[1].endsWith("skill_runner.ts")) {
  runCli();
}
