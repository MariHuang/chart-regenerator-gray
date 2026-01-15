#!/usr/bin/env python3
"""
表格生成脚本
生成灰度色阶的 SVG 表格
"""

import json
import sys
from pathlib import Path

# 灰度色阶颜色映射
GRAYSCALE_COLORS = [
    '#212121',  # 黑色（最深灰）
    '#424242',  # 深灰
    '#616161',  # 中深灰
    '#757575',  # 中灰
    '#9E9E9E',  # 中浅灰
    '#BDBDBD',  # 浅灰
    '#E0E0E0',  # 极浅灰
    '#EEEEEE',  # 极浅灰2
    '#F5F5F5',  # 极浅灰3
    '#FAFAFA',  # 近白
    '#ffffff',  # 白色
]

def generate_svg_table(data, output_path, font_size=14):
    """生成SVG表格"""
    
    title = data.get('title', '')
    columns = data.get('columns', [])
    rows = data.get('rows', [])
    
    # 表格尺寸计算
    col_widths = []
    if columns:
        # 根据内容计算列宽
        for col in columns:
            max_len = max([len(col)] + [len(str(row.get(col, ''))) for row in rows])
            col_widths.append(max(120, max_len * font_size * 0.6))
    else:
        col_widths = [120] * 4
    
    row_height = font_size * 2.5
    header_height = row_height * 1.5
    table_width = sum(col_widths) + 20  # +20 for margins
    table_height = header_height + len(rows) * row_height + 80  # +80 for title and margins
    
    # 创建SVG
    svg_lines = []
    svg_lines.append(f'<?xml version="1.0" encoding="UTF-8"?>')
    svg_lines.append(f'<svg width="{table_width}" height="{table_height}" xmlns="http://www.w3.org/2000/svg">')
    svg_lines.append(f'<style>')
    svg_lines.append(f'  .title {{ font-family: "STHeiti", "PingFang SC", sans-serif; font-size: {font_size + 4}px; font-weight: bold; fill: #212121; }}')
    svg_lines.append(f'  .header {{ font-family: "STHeiti", "PingFang SC", sans-serif; font-size: {font_size}px; font-weight: bold; fill: #212121; }}')
    svg_lines.append(f'  .cell {{ font-family: "STHeiti", "PingFang SC", sans-serif; font-size: {font_size - 2}px; fill: #212121; }}')
    svg_lines.append(f'  .border {{ stroke: #212121; stroke-width: 1; }}')
    svg_lines.append(f'</style>')
    
    # 背景
    svg_lines.append(f'<rect width="100%" height="100%" fill="white"/>')
    
    # 标题
    y_offset = 40
    if title:
        svg_lines.append(f'<text x="{table_width/2}" y="{y_offset}" text-anchor="middle" class="title">{title}</text>')
        y_offset += 50
    
    # 表头背景
    svg_lines.append(f'<rect x="10" y="{y_offset}" width="{table_width - 20}" height="{header_height}" fill="#E0E0E0" class="border"/>')
    
    # 表头文字
    x_offset = 10
    for i, col in enumerate(columns):
        svg_lines.append(f'<text x="{x_offset + col_widths[i]/2}" y="{y_offset + header_height/2 + 5}" text-anchor="middle" class="header">{col}</text>')
        x_offset += col_widths[i]
    
    y_offset += header_height
    
    # 数据行
    for row_idx, row in enumerate(rows):
        row_bg = '#FAFAFA' if row_idx % 2 == 0 else '#FFFFFF'
        svg_lines.append(f'<rect x="10" y="{y_offset}" width="{table_width - 20}" height="{row_height}" fill="{row_bg}" class="border"/>')
        
        x_offset = 10
        for col_idx, col in enumerate(columns):
            cell_text = str(row.get(col, ''))
            svg_lines.append(f'<text x="{x_offset + col_widths[col_idx]/2}" y="{y_offset + row_height/2 + 5}" text-anchor="middle" class="cell">{cell_text}</text>')
            x_offset += col_widths[col_idx]
        
        y_offset += row_height
    
    # 底部边框
    svg_lines.append(f'<line x1="10" y1="{y_offset}" x2="{table_width - 10}" y2="{y_offset}" stroke="#212121" stroke-width="2"/>')
    
    svg_lines.append(f'</svg>')
    
    # 写入文件
    with open(output_path, 'w', encoding='utf-8') as f:
        f.write('\n'.join(svg_lines))
    
    print(f"✅ 表格已生成: {output_path}")

def main():
    if len(sys.argv) < 3:
        print("用法: generate_table.py --data '<json>' --output <file.svg> [--font-size <size>]")
        sys.exit(1)
    
    # 解析参数
    data_arg = None
    output_path = None
    font_size = 14
    
    i = 1
    while i < len(sys.argv):
        if sys.argv[i] == '--data' and i + 1 < len(sys.argv):
            data_arg = sys.argv[i + 1]
            i += 2
        elif sys.argv[i] == '--output' and i + 1 < len(sys.argv):
            output_path = sys.argv[i + 1]
            i += 2
        elif sys.argv[i] == '--font-size' and i + 1 < len(sys.argv):
            font_size = int(sys.argv[i + 1])
            i += 2
        else:
            i += 1
    
    if not data_arg or not output_path:
        print("错误: 缺少必要参数")
        sys.exit(1)
    
    # 解析数据
    try:
        data = json.loads(data_arg)
    except json.JSONDecodeError as e:
        print(f"错误: 无法解析 JSON 数据 - {e}")
        sys.exit(1)
    
    # 生成表格
    generate_svg_table(data, output_path, font_size)

if __name__ == '__main__':
    main()
