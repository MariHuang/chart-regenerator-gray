#!/usr/bin/env python3
"""
图表重新生成脚本
使用 matplotlib 生成灰度色阶的 SVG 图表
"""

import argparse
import json
import sys
from pathlib import Path

import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
import numpy as np
from matplotlib import font_manager

# 支持的字号列表（像素）
SUPPORTED_FONT_SIZES = [10, 12, 14, 16, 18, 20, 22, 24]

# 灰度色阶颜色映射（严格遵循skill文档定义）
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


def setup_grayscale_style(font_size=14):
    """设置 matplotlib 为灰度样式"""
    plt.style.use('default')

    # 设置SVG保存时文字不转曲，保持可编辑状态
    plt.rcParams['svg.fonttype'] = 'none'

    # 配置中文字体
    # 按优先级尝试不同的中文字体
    plt.rcParams['font.sans-serif'] = [
        'STHeiti',           # 黑体
        'PingFang SC',       # 苹方
        'Heiti TC',          # 黑体-繁
        'Arial Unicode MS',  # Arial Unicode
        'DejaVu Sans'        # 默认备用
    ]
    plt.rcParams['axes.unicode_minus'] = False  # 解决负号显示问题

    # 设置字体大小
    plt.rcParams['font.size'] = font_size
    plt.rcParams['axes.titlesize'] = font_size + 2
    plt.rcParams['axes.labelsize'] = font_size
    plt.rcParams['xtick.labelsize'] = font_size - 2
    plt.rcParams['ytick.labelsize'] = font_size - 2
    plt.rcParams['legend.fontsize'] = font_size - 2
    plt.rcParams['figure.titlesize'] = font_size + 4

    # 设置颜色为灰度（严格遵循skill文档定义）
    plt.rcParams['axes.facecolor'] = '#ffffff'
    plt.rcParams['figure.facecolor'] = '#ffffff'
    plt.rcParams['axes.edgecolor'] = '#212121'
    plt.rcParams['axes.labelcolor'] = '#212121'
    plt.rcParams['xtick.color'] = '#212121'
    plt.rcParams['ytick.color'] = '#212121'
    plt.rcParams['text.color'] = '#212121'

    # 设置网格线为浅灰色
    plt.rcParams['grid.color'] = '#E0E0E0'
    plt.rcParams['grid.linestyle'] = '-'
    plt.rcParams['grid.linewidth'] = 0.5


def get_grayscale_colors(n_colors):
    """获取 n 个灰度颜色"""
    if n_colors <= len(GRAYSCALE_COLORS):
        return GRAYSCALE_COLORS[:n_colors]

    # 如果需要更多颜色，生成额外的灰度
    step = 255 // (n_colors - 1)
    colors = [f'#{i:02x}{i:02x}{i:02x}' for i in range(0, 256, step)]
    return colors[:n_colors]


def create_bar_chart(data, output_path, font_size=14):
    """创建柱状图"""
    categories = data.get('categories', [])
    series = data.get('series', [])

    fig, ax = plt.subplots(figsize=(10, 6))

    if len(series) == 1:
        # 单系列柱状图
        colors = get_grayscale_colors(len(categories))
        bars = ax.bar(categories, series[0]['values'], color=colors[0], edgecolor='#212121', linewidth=1)
        ax.set_ylabel(series[0].get('name', '数值'))
    else:
        # 多系列分组柱状图
        x = np.arange(len(categories))
        width = 0.8 / len(series)
        colors = get_grayscale_colors(len(series))

        for i, s in enumerate(series):
            offset = (i - len(series) / 2 + 0.5) * width
            ax.bar(x + offset, s['values'], width, label=s.get('name', f'系列{i+1}'),
                   color=colors[i], edgecolor='#212121', linewidth=1)

        ax.set_xticks(x)
        ax.set_xticklabels(categories)
        ax.legend()

    ax.set_title(data.get('title', ''), fontsize=font_size + 2, color='#212121')
    ax.set_xlabel(data.get('xlabel', ''), fontsize=font_size, color='#212121')

    plt.tight_layout()
    plt.savefig(output_path, format='svg', bbox_inches='tight', facecolor='white', edgecolor='#212121')
    plt.close()


def create_line_chart(data, output_path, font_size=14):
    """创建折线图"""
    categories = data.get('categories', [])
    series = data.get('series', [])

    fig, ax = plt.subplots(figsize=(10, 6))
    colors = get_grayscale_colors(len(series))

    for i, s in enumerate(series):
        marker = ['o', 's', '^', 'D', 'v'][i % 5]
        ax.plot(categories, s['values'], marker=marker, label=s.get('name', f'系列{i+1}'),
                color=colors[i], linewidth=2, markersize=8, markeredgecolor='#212121',
                markeredgewidth=1)

    ax.set_title(data.get('title', ''), fontsize=font_size + 2, color='#212121')
    ax.set_xlabel(data.get('xlabel', ''), fontsize=font_size, color='#212121')
    ax.set_ylabel(data.get('ylabel', '数值'), fontsize=font_size, color='#212121')
    ax.legend(loc='best')
    ax.grid(True, linestyle='--', alpha=0.5)

    plt.tight_layout()
    plt.savefig(output_path, format='svg', bbox_inches='tight', facecolor='white', edgecolor='#212121')
    plt.close()


def create_pie_chart(data, output_path, font_size=14):
    """创建饼图"""
    categories = data.get('categories', [])
    values = data.get('values', [])

    colors = get_grayscale_colors(len(categories))

    fig, ax = plt.subplots(figsize=(8, 8))

    wedges, texts, autotexts = ax.pie(
        values,
        labels=categories,
        colors=colors,
        autopct='%1.1f%%',
        startangle=90,
        textprops={'fontsize': font_size - 2, 'color': '#212121'},
        wedgeprops={'edgecolor': '#212121', 'linewidth': 1}
    )

    # 设置百分比文本颜色（根据背景色）
    for autotext in autotexts:
        autotext.set_color('white' if autotext.get_text() != '' else '#212121')

    ax.set_title(data.get('title', ''), fontsize=font_size + 2, color='#212121')

    plt.tight_layout()
    plt.savefig(output_path, format='svg', bbox_inches='tight', facecolor='white', edgecolor='#212121')
    plt.close()


def create_scatter_chart(data, output_path, font_size=14):
    """创建散点图"""
    x_values = data.get('x_values', [])
    y_values = data.get('y_values', [])

    fig, ax = plt.subplots(figsize=(10, 6))

    # 使用中灰色作为散点颜色
    ax.scatter(x_values, y_values, color='#666666', s=100,
               edgecolors='#212121', linewidth=1, alpha=0.7)

    ax.set_title(data.get('title', ''), fontsize=font_size + 2, color='#212121')
    ax.set_xlabel(data.get('xlabel', 'X'), fontsize=font_size, color='#212121')
    ax.set_ylabel(data.get('ylabel', 'Y'), fontsize=font_size, color='#212121')
    ax.grid(True, linestyle='--', alpha=0.5)

    plt.tight_layout()
    plt.savefig(output_path, format='svg', bbox_inches='tight', facecolor='white', edgecolor='#212121')
    plt.close()


def main():
    parser = argparse.ArgumentParser(description='生成灰度图表')
    parser.add_argument('--data', required=True, help='JSON 格式的图表数据')
    parser.add_argument('--chart-type', required=True,
                       choices=['bar', 'line', 'pie', 'scatter'],
                       help='图表类型')
    parser.add_argument('--output', required=True, help='输出 SVG 文件路径')
    parser.add_argument('--font-size', type=int, default=14,
                       choices=SUPPORTED_FONT_SIZES,
                       help='字体大小（像素）')

    args = parser.parse_args()

    # 解析数据
    try:
        data = json.loads(args.data)
    except json.JSONDecodeError:
        print("错误: 无法解析 JSON 数据", file=sys.stderr)
        sys.exit(1)

    # 设置灰度样式
    setup_grayscale_style(args.font_size)

    # 根据图表类型生成图表
    try:
        if args.chart_type == 'bar':
            create_bar_chart(data, args.output, args.font_size)
        elif args.chart_type == 'line':
            create_line_chart(data, args.output, args.font_size)
        elif args.chart_type == 'pie':
            create_pie_chart(data, args.output, args.font_size)
        elif args.chart_type == 'scatter':
            create_scatter_chart(data, args.output, args.font_size)

        print(f"✅ 图表已生成: {args.output}")
    except Exception as e:
        print(f"错误: 生成图表失败 - {e}", file=sys.stderr)
        sys.exit(1)


if __name__ == '__main__':
    main()
