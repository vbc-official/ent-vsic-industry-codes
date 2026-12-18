<#
.SYNOPSIS
PowerShell runner for standalone skill repository ent-vsic-industry-codes.
#>
[CmdletBinding()]
param(
    [ValidateSet('Info', 'Checklist', 'Template', 'Validate', 'InstallLocal')]
    [string]$Mode = 'Info',
    [string]$Path = '',
    [string]$TargetDir = '.agents/skills/ent-vsic-industry-codes'
)

$ErrorActionPreference = 'Stop'
$SkillId = '006'
$SkillSlug = 'ent-vsic-industry-codes'
$RepoUrl = 'https://github.com/vbc-official/ent-vsic-industry-codes.git'

$RequiredInputs = @(
    @{ Field = 'Mô tả hoạt động kinh doanh'; Detail = 'Mô tả cụ thể sản phẩm, dịch vụ hoặc mô hình kinh doanh thực tế doanh nghiệp dự định triển khai.' },
    @{ Field = 'Danh sách mã ngành hiện có'; Detail = 'Mã số doanh nghiệp hoặc danh mục ngành nghề hiện tại trên Cổng thông tin quốc gia.' },
    @{ Field = 'Cơ cấu sở hữu vốn'; Detail = 'Tỷ lệ vốn góp của nhà đầu tư nước ngoài (nếu có) để đối chiếu cam kết WTO và Nghị định 31/2021/NĐ-CP.' },
    @{ Field = 'Ngành nghề chính dự kiến'; Detail = 'Xác định có thay đổi ngành nghề kinh doanh chính hay chỉ bổ sung ngành phụ.' }
)
$Checklist = @(
    'Bảng ánh xạ mã ngành VSIC cấp 4 kèm mô tả chi tiết hợp lệ.',
    'Báo cáo rà soát ngành nghề kinh doanh có điều kiện và giấy phép con đi kèm.',
    'Bộ hồ sơ thông báo thay đổi ngành nghề (Thông báo, Quyết định, Biên bản họp).',
    'Giấy xác nhận thay đổi nội dung đăng ký doanh nghiệp (sau khi nộp).'
)

switch ($Mode) {
    'Info' {
        [PSCustomObject]@{
            Id = $SkillId
            Slug = $SkillSlug
            Title = 'Tra cứu và bổ sung mã ngành VSIC kinh doanh có điều kiện'
            Category = 'Pháp lý Doanh nghiệp & Đăng ký Kinh doanh'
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
