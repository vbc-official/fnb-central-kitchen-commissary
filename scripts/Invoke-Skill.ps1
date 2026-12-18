<#
.SYNOPSIS
PowerShell runner for standalone skill repository fnb-central-kitchen-commissary.
#>
[CmdletBinding()]
param(
    [ValidateSet('Info', 'Checklist', 'Template', 'Validate', 'InstallLocal')]
    [string]$Mode = 'Info',
    [string]$Path = '',
    [string]$TargetDir = '.agents/skills/fnb-central-kitchen-commissary'
)

$ErrorActionPreference = 'Stop'
$SkillId = '308'
$SkillSlug = 'fnb-central-kitchen-commissary'
$RepoUrl = 'https://github.com/vbc-official/fnb-central-kitchen-commissary.git'

$RequiredInputs = @(
    @{ Field = 'Số lượng & vị trí điểm bán'; Detail = 'Số cửa hàng hiện tại và kế hoạch mở rộng trong 12-24 tháng tới, khoảng cách di chuyển từ bếp trung tâm.' },
    @{ Field = 'Danh mục bán thành phẩm (SKUs)'; Detail = 'Các loại nước dùng, sốt nền, thịt tẩm ướp, bánh, nguyên liệu sơ chế cần sản xuất tập trung.' },
    @{ Field = 'Công suất sản xuất mục tiêu'; Detail = 'Sản lượng trung bình và tối đa (kg, lít, phần) cần cung ứng mỗi ngày/tuần cho toàn hệ thống.' },
    @{ Field = 'Yêu cầu bảo quản & hạn dùng'; Detail = 'Dạng thành phẩm giao (tươi mát 0-4 độ C, cấp đông -18 độ C hay nhiệt độ thường) và thời hạn sử dụng.' }
)
$Checklist = @(
    'Bản mô tả mô hình vận hành Bếp trung tâm (Central Kitchen Operating Model) và sơ đồ phân luồng 1 chiều.',
    'Danh mục SKUs sản xuất tập trung kèm quy cách đóng gói, nhiệt độ bảo quản và hạn sử dụng.',
    'Quy trình Đặt hàng - Sản xuất - Giao nhận nội bộ và Mẫu phiếu xuất/nhập kho có mã lô.',
    'Bảng tính giá thành sản xuất và cơ chế giá chuyển giao nội bộ cho các chi nhánh.'
)

switch ($Mode) {
    'Info' {
        [PSCustomObject]@{
            Id = $SkillId
            Slug = $SkillSlug
            Title = 'Thiết kế vận hành Bếp trung tâm (Central Kitchen) cấp hàng cho chuỗi'
            Category = 'F&B, Nhà hàng, Khách sạn & Du lịch'
            RequiredInputs = $RequiredInputs.Count
            ChecklistItems = $Checklist.Count
            CloneCommand = "git clone $RepoUrl $TargetDir"
        } | Format-List
    }
    'Checklist' {
        for ($i = 0; $i -lt $Checklist.Count; $i++) {
            Write-Output ("{0}. [ ] {1}" -f ($i + 1), $Checklist[$i])
        }
    }
    'Template' {
        $outPath = if ($Path) { $Path } else { "$SkillSlug-input.json" }
        $tpl = [ordered]@{}
        foreach ($item in $RequiredInputs) { $tpl[$item.Field] = '' }
        $tpl | ConvertTo-Json -Depth 4 | Set-Content -Path $outPath -Encoding UTF8
        Write-Output "Created template at $outPath"
    }
    'Validate' {
        if (-not $Path -or -not (Test-Path $Path)) { throw "Provide an existing JSON file via -Path." }
        $payload = Get-Content -Path $Path -Raw -Encoding UTF8 | ConvertFrom-Json
        $missing = @()
        $present = @()
        foreach ($item in $RequiredInputs) {
            $f = $item.Field
            $val = $payload.$f
            if ($null -eq $val -or [string]::IsNullOrWhiteSpace([string]$val)) { $missing += $f } else { $present += $f }
        }
        [PSCustomObject]@{ Skill = $SkillSlug; Ready = ($missing.Count -eq 0); Present = $present; Missing = $missing } | ConvertTo-Json -Depth 4
        if ($missing.Count -gt 0) { exit 2 }
    }
    'InstallLocal' {
        git clone $RepoUrl $TargetDir
    }
}
