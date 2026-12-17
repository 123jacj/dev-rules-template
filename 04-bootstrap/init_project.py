#!/usr/bin/env python3
"""规则库初始化脚本

把本库的项目层与记录层模板复制到目标项目，并按 A 类变量完成替换。
B 类（记录字段）与 C 类（语义占位）保留为填写提示。

用法:
    # 交互式逐项填写
    python init_project.py --target D:/my-project

    # 非交互，缺失项用示例默认值
    python init_project.py --target D:/my-project --yes

    # 全参数指定
    python init_project.py --target D:/my-project \
        --name "My Project" --stack "Python >=3.10" --build uv --yes

全局层（01-global）需手工安装到 ~/.claude，本脚本不触碰用户主目录。
"""
from __future__ import annotations

import argparse
import sys
from pathlib import Path

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8")
    sys.stderr.reconfigure(encoding="utf-8")

RULES_ROOT = Path(__file__).resolve().parent.parent

MAPPING = [
    ("02-project/agents.md.template", "AGENTS.md"),
    ("02-project/CLAUDE.md.template", "CLAUDE.md"),
    ("03-records/01-进度追踪.template.md", "docs/progress.md"),
    ("03-records/02-开发日志.template.md", "docs/dev-log.md"),
]

A_VARS = [
    ("PROJECT_NAME", "name", "项目名", "My Agent"),
    ("PROJECT_POSITIONING", "positioning", "一句话定位", "面向个人使用的 Agent 工具"),
    ("PROJECT_GOAL", "goal", "当前项目目标", "逐步完成一个可实际使用的 Agent 场景"),
    ("PROJECT_BOUNDARY", "boundary", "项目边界 / 暂不做", "只实现进度矩阵中确认的任务"),
    ("TECH_STACK", "stack", "技术栈", "Python >=3.10"),
    ("BUILD_TOOL", "build", "包管理 / 构建工具", "uv"),
    ("STORAGE", "storage", "存储方案", "按当前任务决定"),
    ("DEPENDENCY_POLICY", "dependency", "依赖策略", "新增依赖前说明必要性"),
    ("INVARIANTS", "invariants", "必须保持的不变量", "外部副作用须有明确授权"),
]


def collect_values(args: argparse.Namespace) -> dict[str, str]:
    values: dict[str, str] = {}
    for var, arg_name, prompt, default in A_VARS:
        cli_val = getattr(args, arg_name, None)
        if cli_val is not None:
            values[var] = cli_val
            continue
        if args.yes:
            values[var] = default
            continue
        try:
            ans = input(f"{prompt}（{var}，回车用示例「{default}」）: ").strip()
        except EOFError:
            ans = ""
        values[var] = ans or default
    return values


def build_parser() -> argparse.ArgumentParser:
    ap = argparse.ArgumentParser(description="规则库初始化：创建四个核心控制文件和归档目录，并替换项目变量")
    ap.add_argument("--target", required=True, help="目标项目目录")
    ap.add_argument("--yes", action="store_true", help="不交互，缺失项用示例默认值")
    ap.add_argument("--force", action="store_true", help="覆盖已存在的文件")
    for _, arg_name, _, _ in A_VARS:
        ap.add_argument("--" + arg_name.replace("_", "-"), dest=arg_name, default=None)
    return ap


def main() -> int:
    args = build_parser().parse_args()
    target = Path(args.target).expanduser().resolve()

    if RULES_ROOT.name != "rules" and not (RULES_ROOT / "02-project").is_dir():
        print(f"✗ 未找到模板目录，请在 rules 库内运行本脚本（当前推断根：{RULES_ROOT}）")
        return 2

    values = collect_values(args)
    target.mkdir(parents=True, exist_ok=True)

    created: list[str] = []
    skipped: list[str] = []
    missing: list[str] = []

    for src_rel, dst_rel in MAPPING:
        src = RULES_ROOT / src_rel
        if not src.is_file():
            missing.append(src_rel)
            continue
        dst = target / dst_rel
        if dst.exists() and not args.force:
            skipped.append(dst_rel)
            continue
        dst.parent.mkdir(parents=True, exist_ok=True)
        text = src.read_text(encoding="utf-8")
        for var, val in values.items():
            text = text.replace("{{" + var + "}}", val)
        dst.write_text(text, encoding="utf-8", newline="\n")
        created.append(dst_rel)

    # Prepare the historical matrix archive directory during initialization.
    (target / "docs" / "archive" / "progress").mkdir(parents=True, exist_ok=True)

    leftover: list[tuple[str, str]] = []
    for md in target.rglob("*.md"):
        try:
            content = md.read_text(encoding="utf-8")
        except (UnicodeDecodeError, OSError):
            continue
        for var in values:
            if "{{" + var + "}}" in content:
                leftover.append((str(md.relative_to(target)), var))

    print("\n=== 初始化结果 ===")
    print(f"目标目录: {target}")
    print(f"已创建: {len(created)} 个文件")
    for item in created:
        print(f"  + {item}")
    if skipped:
        print(f"已跳过（已存在，用 --force 覆盖）: {len(skipped)} 个")
        for item in skipped:
            print(f"  = {item}")
    if missing:
        print(f"⚠️ 模板缺失: {len(missing)} 个")
        for item in missing:
            print(f"  ! {item}")

    print(f"\nA 类变量已替换: {len(values)} 个")
    if leftover:
        print("⚠️ 仍有 A 类变量残留:")
        for path, var in leftover:
            print(f"  {path}: {{{{{var}}}}}")
        return 1

    print("✅ A 类变量已全部替换")
    print("\n下一步:")
    print("  1. 在 CLAUDE.md 填写项目背景和关键决定")
    print("  2. 在 docs/progress.md 建立全项目任务矩阵")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
