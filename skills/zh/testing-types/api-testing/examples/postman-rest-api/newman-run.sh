#!/usr/bin/env bash
set -euo pipefail

# 使用示例内的集合和环境。仅在明确请求时启用第三方 HTML 报告器。
dir="$(cd "$(dirname "$0")" && pwd)"
args=(run "$dir/User-API-Tests.postman_collection.json" -e "$dir/API-Environment.postman_environment.json")
iterations=1
delay=100
color=on
html=0

while (( $# )); do
  case "$1" in
    -h|--help)
      echo "用法: $0 [-f 文件夹] [-i 迭代次数] [-d 延迟毫秒] [--no-color] [--bail] [--html]"
      exit 0 ;;
    -f|--folder) args+=(--folder "${2:?缺少文件夹名称}"); shift ;;
    -i|--iteration) iterations="${2:?缺少迭代次数}"; shift ;;
    -d|--delay) delay="${2:?缺少延迟毫秒数}"; shift ;;
    --no-color) color=off ;;
    --bail) args+=(--bail) ;;
    --html) html=1 ;;
    *) echo "未知参数: $1" >&2; exit 2 ;;
  esac
  shift
done
if [[ ! "$iterations" =~ ^[1-9][0-9]*$ || ! "$delay" =~ ^[0-9]+$ ]]; then
  echo "迭代次数必须为正整数，延迟必须为非负整数" >&2
  exit 2
fi
args+=(--iteration-count "$iterations" --delay-request "$delay" --color "$color" --timeout-request 10000)
if (( ! html )); then
  exec newman "${args[@]}" --reporters cli
fi

mkdir -p "$dir/reports"
report_dir=$(mktemp -d "$dir/reports/run.XXXXXXXX")
report="$report_dir/report.html"
newman "${args[@]}" --reporters cli,html --reporter-html-export "$report"
if [[ ! -s "$report" ]]; then
  echo "未生成 HTML 报告，请检查 newman-reporter-html 是否已安装" >&2
  exit 1
fi
echo "报告已生成: $report"
