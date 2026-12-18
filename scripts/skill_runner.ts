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
