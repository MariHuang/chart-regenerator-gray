# Chart Regenerator Gray

基于matplotlib和Python的灰度图表重新生成工具，与[chart-data-extractor](https://github.com/MariHuang/chart-data-extractor)配合使用。

## 功能特性

- 🎨 **灰度配色方案**：使用11种标准灰度色值（#212121 到 #FFFFFF）
- 📊 **支持多种图表类型**：柱状图、折线图、饼图、散点图
- 📋 **支持表格生成**：生成可编辑的SVG表格
- 📏 **规范字号**：支持8种标准字号（10px-24px）
- ✏️ **可编辑文字**：所有图表和表格的文字保持为SVG文本对象，可在Illustrator等软件中直接编辑
- 💾 **SVG矢量输出**：生成可无损缩放的矢量图

## 安装依赖

```bash
pip3 install matplotlib numpy
```

## 使用方法

### 生成图表

```bash
python3 scripts/generate_chart.py \
  --data '{"title": "图表标题", "categories": ["A", "B"], "series": [{"name": "系列1", "values": [10, 20]}]}' \
  --chart-type bar \
  --output output.svg \
  --font-size 14
```

### 生成表格

```bash
python3 scripts/generate_table.py \
  --data '{"title": "表格标题", "columns": ["列1", "列2"], "rows": [{"列1": "值1", "列2": "值2"}]}' \
  --output table.svg \
  --font-size 14
```

## 图表类型

| 类型 | 参数 | 说明 |
|------|------|------|
| 柱状图 | `bar` | 单系列或多系列分组柱状图 |
| 折线图 | `line` | 单系列或多系列折线图 |
| 饼图 | `pie` | 标准饼图，带百分比标签 |
| 散点图 | `scatter` | 二维散点图 |
| 表格 | 使用generate_table.py | 数据表格 |

## 配色方案

使用灰度色阶，从黑色到白色的11个层级：

```
#212121 → #424242 → #616161 → #757575 → #9E9E9E → #BDBDBD →
#E0E0E0 → #EEEEEE → #F5F5F5 → #FAFAFA → #FFFFFF
```

## 字号选项

- 10px - 小型图表
- 12px - 标准小型图表
- 14px - 默认字号（推荐）
- 16px - 中型图表
- 18px - 大型图表
- 20px - 需要清晰阅读的图表
- 22px - 展示用大图表
- 24px - 超大尺寸图表

## 配合使用

本工具与 [chart-data-extractor](https://github.com/MariHuang/chart-data-extractor) 配合使用：

1. 使用 chart-data-extractor 从图表图像中提取数据
2. 使用 chart-regenerator-gray 重新生成灰度样式的图表

## 特色功能

### 可编辑文字

所有生成的图表和表格，文字都保持为SVG `<text>` 元素，而非转换为路径。这意味着：
- ✅ 可在Illustrator、Inkscape等矢量软件中直接编辑文字
- ✅ 可修改字体、字号、颜色等属性
- ✅ 可修正错别字或更新数据标签

### 中文字体支持

自动配置中文字体（按优先级）：
- STHeiti（黑体）
- PingFang SC（苹方）
- Heiti TC（黑体-繁）
- Arial Unicode MS

## 项目结构

```
chart-regenerator-gray/
├── scripts/
│   ├── generate_chart.py    # 图表生成脚本
│   └── generate_table.py    # 表格生成脚本
├── SKILL.md                  # Skill配置文件
├── README.md                 # 项目说明
└── .gitignore               # Git忽略文件
```

## 许可证

MIT License

## 作者

MariHuang

## 相关项目

- [chart-data-extractor](https://github.com/MariHuang/chart-data-extractor) - 图表数据提取工具
