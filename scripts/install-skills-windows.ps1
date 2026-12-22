param(
  [ValidateSet("claude", "claudecode", "cursor", "codex", "kiro", "opencode", "trae", "all")]
  [string]$Tool = "all",

  [ValidateSet("zh", "en", "all")]
  [string]$Lang = "all",

  [string]$Skill = "all",

  [string]$Dest = "",

  [switch]$DryRun
)

$ErrorActionPreference = "Stop"

$ScriptDir = Split-Path -Parent $MyInvocation.MyCommand.Path
$RepoRoot = Resolve-Path (Join-Path $ScriptDir "..")
$SkillsRoot = Join-Path $RepoRoot "skills"

function Get-DefaultDestForTool {
  param([string]$ToolName)
  switch ($ToolName) {
    "claude"      { return (Join-Path $HOME ".claude\skills") }
    "claudecode"  { return (Join-Path $HOME ".claude\skills") }
    "cursor"      { return (Join-Path $HOME ".cursor\skills") }
    "codex"       { return (Join-Path $HOME ".codex\skills") }
    "kiro"        { return (Join-Path $HOME ".kiro\skills") }
    "opencode"    { return (Join-Path $HOME ".opencode\skills") }
    "trae"        { return (Join-Path $HOME ".trae\skills") }
    default   { throw "Unsupported tool: $ToolName" }
  }
}

function Get-SkillDirs {
  param(
    [string]$LangName,
    [string]$SectionDir,
    [string]$LangFilter
  )
  if (-not (Test-Path $SectionDir)) { return @() }
  $dirs = Get-ChildItem -Path $SectionDir -Directory
  if ($Skill -ne "all") {
    $dirs = $dirs | Where-Object { $_.Name -eq $Skill }
  }
  return $dirs
}

# 为比较包生成稳定清单，不依赖时间戳。
function Get-PackageManifest {
  param([string]$Root)
  # 使用同一文件系统提供程序解析根路径，兼容 Windows 的短路径别名。
  $rootPath = (Get-Item -LiteralPath $Root -Force).FullName.TrimEnd([char[]]"\/")
  Get-ChildItem -LiteralPath $rootPath -Recurse -Force | Sort-Object FullName | ForEach-Object {
    $relative = $_.FullName.Substring($rootPath.Length).TrimStart([char[]]"\/")
    if ($_.PSIsContainer) { "D|$relative" }
    else {
      # Windows PowerShell 5.1 的模块加载可能不可用，直接使用 .NET 计算哈希。
      $sha = [Security.Cryptography.SHA256]::Create()
      $stream = $null
      try {
        $stream = [IO.File]::OpenRead($_.FullName)
        $hash = [BitConverter]::ToString($sha.ComputeHash($stream)).Replace("-", "")
        "F|$relative|$hash"
      } finally {
        if ($stream) { $stream.Dispose() }
        $sha.Dispose()
      }
    }
  }
}

function Sync-SkillDir {
  param(
    [string]$Source,
    [string]$Target
  )
  if ($DryRun) {
    Write-Host "[DRY-RUN] replace $Source -> $Target; existing content is backed up outside discovery paths"
    return
  }
  if (Test-Path -LiteralPath $Target) {
    $item = Get-Item -LiteralPath $Target -Force
    if (-not $item.PSIsContainer -or ($item.Attributes -band [IO.FileAttributes]::ReparsePoint)) {
      throw "Refusing non-directory or symlink target: $Target"
    }
  }

  # 完成暂存与过滤后才移动旧包；复制异常不能删除原安装。
  $targetParent = Split-Path -Parent $Target
  New-Item -ItemType Directory -Force -Path $targetParent | Out-Null
  $stage = Join-Path $targetParent (".skill-install." + [Guid]::NewGuid().ToString("N"))
  $backup = $null
  $previous = $null
  New-Item -ItemType Directory -Path $stage | Out-Null
  try {
    Get-ChildItem -LiteralPath $Source -Force | ForEach-Object {
      Copy-Item -LiteralPath $_.FullName -Destination $stage -Recurse -Force
    }
    Get-ChildItem -LiteralPath $stage -Recurse -Force -Directory |
      Where-Object { $_.Name -eq "__pycache__" } |
      Sort-Object { $_.FullName.Length } -Descending |
      ForEach-Object { Remove-Item -LiteralPath $_.FullName -Recurse -Force }
    Get-ChildItem -LiteralPath $stage -Recurse -Force -File |
      Where-Object { $_.Name -eq ".DS_Store" -or $_.Extension -eq ".pyc" } |
      ForEach-Object { Remove-Item -LiteralPath $_.FullName -Force }

    if (Test-Path -LiteralPath $Target) {
      # 内容相同则不制造重复备份；清单同时比较目录、隐藏文件和文件内容。
      $sourceManifest = @(Get-PackageManifest -Root $stage)
      $targetManifest = @(Get-PackageManifest -Root $Target)
      if (($sourceManifest -join "`n") -ceq ($targetManifest -join "`n")) { return }
      $backupRoot = Join-Path $HOME ".awesome-qa-skills-backups"
      $sameVolume = [IO.Path]::GetPathRoot($item.FullName) -ieq [IO.Path]::GetPathRoot([IO.Path]::GetFullPath($backupRoot))
      $backupDir = Join-Path $backupRoot ((Split-Path -Leaf $Target) + "." + [Guid]::NewGuid().ToString("N"))
      $backup = Join-Path $backupDir "package"
      if (-not $sameVolume) {
        # 跨卷复制无法可靠保留重解析点，遇到链接时保留原包并停止。
        $directories = New-Object 'System.Collections.Generic.Stack[string]'
        $directories.Push($item.FullName)
        while ($directories.Count -gt 0) {
          $directory = $directories.Pop()
          foreach ($entry in Get-ChildItem -LiteralPath $directory -Force) {
            if ($entry.Attributes -band [IO.FileAttributes]::ReparsePoint) {
              throw "Cannot safely back up a package containing links across volumes: $($entry.FullName)"
            }
            if ($entry.PSIsContainer) { $directories.Push($entry.FullName) }
          }
        }
      }
      New-Item -ItemType Directory -Force -Path $backupDir | Out-Null
      if ($sameVolume) {
        Move-Item -LiteralPath $Target -Destination $backup
      } else {
        # 先复制并核对清单，再在目标卷内重命名旧包以便失败时恢复。
        try {
          Copy-Item -LiteralPath $Target -Destination $backup -Recurse -Force
          $backupManifest = @(Get-PackageManifest -Root $backup)
          if (($targetManifest -join [Environment]::NewLine) -cne ($backupManifest -join [Environment]::NewLine)) {
            throw "Cross-volume backup verification failed: $backup"
          }
        } catch {
          if (Test-Path -LiteralPath $backupDir) { Remove-Item -LiteralPath $backupDir -Recurse -Force }
          throw
        }
        $previous = Join-Path $targetParent (".skill-previous." + [Guid]::NewGuid().ToString("N"))
        Move-Item -LiteralPath $Target -Destination $previous
        try {
          $previousManifest = @(Get-PackageManifest -Root $previous)
          if (($previousManifest -join [Environment]::NewLine) -cne ($backupManifest -join [Environment]::NewLine)) {
            throw "Original package changed during backup: $previous"
          }
        } catch {
          if (-not (Test-Path -LiteralPath $Target)) { Move-Item -LiteralPath $previous -Destination $Target }
          throw
        }
      }
      Write-Host "Backup: $backup (retained until manually removed; restore to $Target)"
    }
    try {
      Move-Item -LiteralPath $stage -Destination $Target
    } catch {
      if (-not (Test-Path -LiteralPath $Target)) {
        if ($previous) { Move-Item -LiteralPath $previous -Destination $Target }
        elseif ($backup) { Move-Item -LiteralPath $backup -Destination $Target }
      }
      throw
    }
    if ($previous -and (Test-Path -LiteralPath $previous)) {
      Remove-Item -LiteralPath $previous -Recurse -Force
    }
  } finally {
    if (Test-Path -LiteralPath $stage) { Remove-Item -LiteralPath $stage -Recurse -Force }
  }
}

function Install-ForTool {
  param([string]$ToolName)

  if ($ToolName -eq "claudecode") {
    $ToolName = "claude"
  }

  $targetRoot = $Dest
  if ([string]::IsNullOrWhiteSpace($targetRoot)) {
    $targetRoot = Get-DefaultDestForTool -ToolName $ToolName
  }

  Write-Host "==> Installing skills for tool: $ToolName"
  Write-Host "    Target: $targetRoot"
  Write-Host "    Language: $Lang"

  $sections = @("testing-types", "testing-workflows", "skill-engineering")
  $langs = @()
  if ($Lang -eq "all") {
    $langs = @("zh", "en")
  } else {
    $langs = @($Lang)
  }

  foreach ($langName in $langs) {
    foreach ($section in $sections) {
      $sectionDir = Join-Path (Join-Path $SkillsRoot $langName) $section
      $skillDirs = Get-SkillDirs -LangName $langName -SectionDir $sectionDir -LangFilter $Lang
      foreach ($skillDir in $skillDirs) {
        $dst = Join-Path (Join-Path (Join-Path $targetRoot $langName) $section) $skillDir.Name
        Sync-SkillDir -Source $skillDir.FullName -Target $dst
      }
    }
  }
}

if (-not (Test-Path (Join-Path $SkillsRoot "zh")) -or -not (Test-Path (Join-Path $SkillsRoot "en"))) {
  throw "skills source not found under: $SkillsRoot"
}

$tools = @()
if ($Tool -eq "all") {
  $tools = @("claude", "cursor", "codex", "kiro", "opencode", "trae")
} else {
  $tools = @($Tool)
}

# 必须在创建目标目录前确认有实际匹配。
$matchedCount = 0
foreach ($language in @("zh", "en")) {
  if ($Lang -ne "all" -and $Lang -ne $language) { continue }
  foreach ($section in @("testing-types", "testing-workflows", "skill-engineering")) {
    $sectionDir = Join-Path (Join-Path $SkillsRoot $language) $section
    $matchedCount += @(Get-SkillDirs -LangName $language -SectionDir $sectionDir -LangFilter $Lang).Count
  }
}
if ($matchedCount -eq 0) { throw "No matching skills: tool=$Tool lang=$Lang skill=$Skill (matches=0)" }
Write-Host "Matched packages per target: $matchedCount"

foreach ($t in $tools) {
  Install-ForTool -ToolName $t
}

if ($DryRun) {
  Write-Host "Dry-run completed. No files were written."
} else {
  Write-Host "Installation completed."
}
