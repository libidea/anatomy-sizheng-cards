#!/usr/bin/env python3
"""
解剖学课程思政卡片生成器 (Anatomy SiZheng Card Generator)
将 HTML 卡片转换为 PNG / PDF 格式

依赖安装：
    pip install playwright && playwright install chromium
    # 或者
    pip install weasyprint  （仅PDF，不需要浏览器）

用法：
    python card_generator.py --input <html_dir> --output <output_dir> --format png|pdf|all [--style default] [--size medium]
"""

import argparse
import os
import sys
import json
import re
from pathlib import Path
from datetime import datetime


def find_html_files(input_dir: str) -> list:
    """查找目录下所有卡片HTML文件"""
    input_path = Path(input_dir)
    html_files = list(input_path.glob("card_*.html"))
    if not html_files:
        html_files = list(input_path.glob("*.html"))
        # 排除 index 文件
        html_files = [f for f in html_files if f.name != "index.html"]
    return sorted(html_files)


def convert_html_to_png(html_file: Path, output_dir: str, style: str = "default", size: str = "medium") -> str:
    """使用 Playwright 将单张 HTML 转换为 PNG"""
    try:
        from playwright.sync_api import sync_playwright
    except ImportError:
        print("[ERROR] 需要安装 playwright: pip install playwright && playwright install chromium")
        sys.exit(1)

    size_map = {
        "small": {"width": 300, "height": 400},
        "medium": {"with": 400, "height": 550},
        "large": {"width": 600, "height": 800},
        "portrait-tall": {"width": 450, "height": 700},
        "landscape-wide": {"width": 700, "height": 450},
    }
    viewport = size_map.get(size, size_map["medium"])

    out_path = Path(output_dir)
    out_path.mkdir(parents=True, exist_ok=True)
    out_file = out_path / f"{html_file.stem}.png"

    with sync_playwright() as p:
        browser = p.chromium.launch()
        page = browser.new_page(
            viewport=viewport,
            device_scale_factor=2,  # 2x 高清渲染
        )
        page.goto(f"file://{html_file.absolute()}")
        page.wait_for_load_state("networkidle")
        page.screenshot(path=str(out_file), full_page=True)
        browser.close()

    return str(out_file)


def convert_html_to_pdf(html_file: Path, output_dir: str) -> str:
    """使用 Playwright 将 HTML 转换为 PDF"""
    try:
        from playwright.sync_api import sync_playwright
    except ImportError:
        # 回退到 weasyprint
        return _convert_with_weasyprint(html_file, output_dir)

    out_path = Path(output_dir)
    out_path.mkdir(parents=True, exist_ok=True)
    out_file = out_path / f"{html_file.stem}.pdf"

    with sync_playwright() as p:
        browser = p.chromium.launch()
        page = browser.new_page()
        page.goto(f"file://{html_file.absolute()}")
        page.wait_for_load_state("networkidle")
        page.pdf(
            path=str(out_file),
            format="A4",
            print_background=True,
            margin={"top": "0.5cm", "bottom": "0.5cm", "left": "0.5cm", "right": "0.5cm"},
        )
        browser.close()

    return str(out_file)


def _convert_with_weasyprint(html_file: Path, output_dir: str) -> str:
    """使用 WeasyPrint 作为 PDF 生成的回退方案"""
    try:
        from weasyprint import HTML
    except ImportError:
        print("[ERROR] PDF 转换需要 playwright 或 weasyprint")
        print("        安装方式一: pip install playwright && playwright install chromium")
        print("        安装方式二: pip install weasyprint")
        sys.exit(1)

    out_path = Path(output_dir)
    out_path.mkdir(parents=True, exist_ok=True)
    out_file = out_path / f"{html_file.stem}.pdf"
    
    HTML(filename=str(html_file)).write_pdf(str(out_file))
    return str(out_file)


def generate_index_page(html_files: list, output_dir: str, style_info: dict = None) -> str:
    """生成汇总索引页面"""
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    cards_html = ""
    for i, hf in enumerate(html_files):
        cards_html += f"""
        <div class="card-thumb">
            <a href="{hf.name}" target="_blank">
                <div class="thumb-placeholder">卡片 {i+1}</div>
                <span class="thumb-name">{hf.stem.replace('card_', '')}</span>
            </a>
        </div>
        """

    index_content = f"""<!DOCTYPE html>
<html lang="zh-CN">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>解剖学思政卡片集</title>
    <style>
        * {{ margin: 0; padding: 0; box-sizing: border-box; }}
        body {{
            font-family: -apple-system, "Noto Sans SC", "Microsoft YaHei", sans-serif;
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            min-height: 100vh;
            padding: 40px 20px;
        }}
        .container {{ max-width: 1200px; margin: 0 auto; }}
        h1 {{
            text-align: center;
            color: white;
            font-size: 2.4em;
            margin-bottom: 10px;
            text-shadow: 2px 2px 4px rgba(0,0,0,0.3);
        }}
        .subtitle {{
            text-align: center;
            color: rgba(255,255,255,0.85);
            font-size: 1em;
            margin-bottom: 40px;
        }}
        .grid {{
            display: grid;
            grid-template-columns: repeat(auto-fill, minmax(220px, 1fr));
            gap: 24px;
            padding: 20px;
        }}
        .card-thumb a {{
            display: block;
            text-decoration: none;
            color: inherit;
        }}
        .thumb-placeholder {{
            background: white;
            border-radius: 12px;
            height: 300px;
            display: flex;
            align-items: center;
            justify-content: center;
            font-size: 1.2em;
            color: #666;
            box-shadow: 0 4px 15px rgba(0,0,0,0.15);
            transition: transform 0.2s, box-shadow 0.2s;
        }}
        .card-thumb:hover .thumb-placeholder {{
            transform: translateY(-5px);
            box-shadow: 0 8px 25px rgba(0,0,0,0.25);
        }}
        .thumb-name {{
            display: block;
            text-align: center;
            color: white;
            margin-top: 10px;
            font-size: 0.95em;
        }}
        .footer {{
            text-align: center;
            color: rgba(255,255,255,0.6);
            margin-top: 50px;
            font-size: 0.85em;
        }}
    </style>
</head>
<body>
    <div class="container">
        <h1>🫀 解剖学课程思政卡片集</h1>
        <p class="subtitle">共 {len(html_files)} 张卡片 · 生成时间 {timestamp}</p>
        <div class="grid">
            {cards_html}
        </div>
        <p class="footer">Anatomy SiZheng Cards · 思政教育与医学人文的交汇点</p>
    </div>
</body>
</html>"""

    index_file = Path(output_dir) / "index.html"
    index_file.write_text(index_content, encoding="utf-8")
    return str(index_file)


def main():
    parser = argparse.ArgumentParser(description="解剖学思政卡片格式转换工具")
    parser.add_argument("--input", "-i", required=True, help="包含卡片HTML文件的目录")
    parser.add_argument("--output", "-o", required=True, help="输出目录")
    parser.add_argument("--format", "-f", choices=["png", "pdf", "all"], default="png",
                        help="输出格式（默认: png）")
    parser.add_argument("--style", "-s", default="default",
                        help="卡片风格名称（用于未来扩展）")
    parser.add_argument("--size", choices=["small", "medium", "large", "portrait-tall", "landscape-wide"],
                        default="medium", help="卡片尺寸（默认: medium，仅PNG生效）")
    args = parser.parse_args()

    html_files = find_html_files(args.input)
    if not html_files:
        print(f"[ERROR] 在 {args.input} 中未找到卡片HTML文件")
        sys.exit(1)

    print(f"找到 {len(html_files)} 张卡片HTML文件")
    
    # 生成索引页
    idx = generate_index_page(html_files, args.output)
    print(f"✓ 索引页已生成: {idx}")

    results = []

    if args.format in ("png", "all"):
        print(f"\n正在转换为 PNG ({args.size} 尺寸)...")
        for hf in html_files:
            out = convert_html_to_png(hf, args.output, args.style, args.size)
            results.append(out)
            print(f"  ✓ {out}")

    if args.format in ("pdf", "all"):
        print(f"\n正在转换为 PDF...")
        pdf_list = []
        for hf in html_files:
            out = convert_html_to_pdf(hf, args.output)
            pdf_list.append(out)
            print(f"  ✓ {out}")
        results.extend(pdf_list)

    print(f"\n✅ 全部完成！共生成 {len(results)} 个文件，保存在: {args.output}")


if __name__ == "__main__":
    main()
