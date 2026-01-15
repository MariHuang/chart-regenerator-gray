---
name: chart-regenerator-gray
description: 根据chart-data-extractor提供的结构化数据重新生成灰度图表。使用matplotlib生成SVG格式图表，严格保持原始图表类型（柱状图、折线图、饼图、散点图）。支持字号选择（10px、12px、14px、16px、18px、20px、22px、24px）和灰度色阶配色。当用户要求基于提取的图表数据重新生成图表、应用灰度样式、生成SVG矢量图时使用此skill。必须与chart-data-extractor配合使用。
---

# Chart Regenerator Gray

## Overview

此skill根据chart-data-extractor提取的结构化数据重新生成图表，使用灰度色阶配色方案，输出SVG矢量图格式。

**核心特性**：
- 🎨 **灰度配色**：仅使用黑白灰色阶，支持11种标准色值（#212121、#424242、#616161、#757575、#9E9E9E、#BDBDBD、#E0E0E0、#EEEEEE、#F5F5F5、#FAFAFA、#FFFFFF）
- 📏 **规范字号**：支持8种标准字号（10px、12px、14px、16px、18px、20px、22px、24px）
- 📊 **保持类型**：严格保持原始图表类型，不改变图表形式
- 🎯 **SVG输出**：生成可无损缩放的矢量图，保存在Download里

## Quick Start

当用户从chart-data-extractor获得数据后，要求重新生成图表时：

1. **解析输入数据**：从chart-data-extractor的输出中提取图表类型和数据
2. **确定字号**：根据用户需求或图表尺寸选择合适的字号（默认14px）
3. **转换数据格式**：将Markdown表格转换为JSON格式供脚本使用
4. **生成图表**：调用`generate_chart.py`脚本生成SVG图表
5. **验证结果**：检查生成的SVG图表是否准确反映原始数据

## Supported Chart Types

此skill支持以下图表类型的重新生成（必须与原始类型一致）：

### 柱状图 (Bar Charts)
- 单系列柱状图
- 多系列分组柱状图
- 堆叠柱状图

### 折线图 (Line Charts)
- 单系列折线图
- 多系列折线图
- 带标记点的折线图

### 饼图 (Pie Charts)
- 标准饼图
- 带百分比标签的饼图

### 表格 (Form Charts)
- 标准表格

### 散点图 (Scatter Plots)
- 二维散点图

## Font Size Options

支持的字号（像素）：

| 字号 | 适用场景 |
|------|----------|
| 10px | 小型图表、紧凑布局 |
| 12px | 标准小型图表 |
| 14px | 默认字号（推荐） |
| 16px | 中型图表 |
| 18px | 大型图表 |
| 20px | 需要清晰阅读的图表 |
| 22px | 展示用大图表 |
| 24px | 超大尺寸图表 |

**默认使用14px**，除非用户明确指定其他字号。

## Color Scheme

使用灰度色阶，从黑色到白色的11个层级：

```
#212121 → #424242 → #616161 → #757575 → #9E9E9E → #BDBDBD →
#E0E0E0 → #EEEEEE → #F5F5F5 → #FAFAFA → #FFFFFF
```

**配色规则**：
- 数据系列：从深灰到浅灰分配，灰度差异大一点
- 边框：黑色
- 网格线：浅灰色 (#E5E8EE)
- 文字：黑色
- 背景：白色

## Workflow

### Step 1: 解析输入数据

从chart-data-extractor的输出中识别：

```markdown
## 季度销售数据

**⚠️ 图表类型:** 分组柱状图 - 必须保持为柱状图，不得改为折线图或其他类型
**说明:** 3个产品在4个季度的销售对比

| 季度 | 产品A | 产品B | 产品C |
|------|-------|-------|-------|
| Q1   | 45    | 32    | 58    |
| Q2   | 52    | 41    | 63    |

**备注:**
- ⚠️ 图表类型: 分组柱状图（垂直）
- 单位: 万元
```

**关键信息提取**：
- 图表类型：`分组柱状图` → 映射为 `bar`
- 数据表格：转换为JSON格式
- 标题、单位等元数据

### Step 2: 转换数据格式

将Markdown表格转换为脚本所需的JSON格式：

**柱状图/折线图（多系列）**：
```json
{
  "title": "季度销售数据",
  "xlabel": "季度",
  "ylabel": "销售额（万元）",
  "categories": ["Q1", "Q2"],
  "series": [
    {"name": "产品A", "values": [45, 52]},
    {"name": "产品B", "values": [32, 41]},
    {"name": "产品C", "values": [58, 63]}
  ]
}
```

**柱状图（单系列）**：
```json
{
  "title": "季度销售数据",
  "xlabel": "季度",
  "categories": ["Q1", "Q2", "Q3", "Q4"],
  "series": [
    {"name": "销售额", "values": [45, 52, 38, 61]}
  ]
}
```

**饼图**：
```json
{
  "title": "市场份额分布",
  "categories": ["产品A", "产品B", "产品C", "产品D", "其他"],
  "values": [35, 25, 20, 15, 5]
}
```

**散点图**：
```json
{
  "title": "广告投入与销售额关系",
  "xlabel": "广告投入（万元）",
  "ylabel": "销售额（万元）",
  "x_values": [10, 20, 30, 40, 50],
  "y_values": [45, 52, 58, 63, 70]
}
```

### Step 3: 确定图表类型映射

从chart-data-extractor的"图表类型"字段映射到脚本参数：

| chart-data-extractor类型 | 脚本参数 |
|--------------------------|----------|
| 分组柱状图、柱状图、条形图、堆叠柱状图 | `bar` |
| 折线图、曲线图、面积图 | `line` |
| 饼图、环形图 | `pie` |
| 散点图、气泡图 | `scatter` |

**⚠️ 重要**：必须严格保持原始图表类型，不得转换。

### Step 4: 生成图表

使用`generate_chart.py`脚本生成SVG图表：

```bash
python3 scripts/generate_chart.py \
  --data '{"title": "季度销售数据", "categories": ["Q1", "Q2"], "series": [{"name": "产品A", "values": [45, 52]}]}' \
  --chart-type bar \
  --output output.svg \
  --font-size 14
```

**参数说明**：
- `--data`: JSON格式的图表数据
- `--chart-type`: 图表类型（bar/line/pie/scatter）
- `--output`: 输出SVG文件路径
- `--font-size`: 字号（10/12/14/16/18/20/22/24），默认14

### Step 5: 验证结果

生成后检查：
- [ ] SVG文件已成功创建
- [ ] 数据准确无误
- [ ] 图表类型与原始一致
- [ ] 字号符合要求
- [ ] 颜色为灰度色阶
- [ ] 标题、标签清晰可读

## Examples

### Example 1: 柱状图

**输入**（来自chart-data-extractor）：
```markdown
## 季度销售数据

**⚠️ 图表类型:** 分组柱状图
| 季度 | 产品A | 产品B |
|------|-------|-------|
| Q1   | 45    | 32    |
| Q2   | 52    | 41    |
```

**执行**：
```bash
python3 scripts/generate_chart.py \
  --data '{"title": "季度销售数据", "xlabel": "季度", "categories": ["Q1", "Q2"], "series": [{"name": "产品A", "values": [45, 52]}, {"name": "产品B", "values": [32, 41]}]}' \
  --chart-type bar \
  --output chart.svg \
  --font-size 14
```

### Example 2: 饼图

**输入**（来自chart-data-extractor）：
```markdown
## 市场份额分布

**⚠️ 图表类型:** 标准饼图
| 类别   | 百分比 |
|--------|--------|
| 产品A  | 35%    |
| 产品B  | 25%    |
```

**执行**：
```bash
python3 scripts/generate_chart.py \
  --data '{"title": "市场份额分布", "categories": ["产品A", "产品B"], "values": [35, 25]}' \
  --chart-type pie \
  --output pie_chart.svg \
  --font-size 16
```

### Example 3: 折线图

**输入**（来自chart-data-extractor）：
```markdown
## 温度变化趋势

**⚠️ 图表类型:** 折线图
| 时间 | 温度 |
|------|------|
| 8:00 | 22   |
| 12:00| 28   |
```

**执行**：
```bash
python3 scripts/generate_chart.py \
  --data '{"title": "温度变化趋势", "xlabel": "时间", "ylabel": "温度（℃）", "categories": ["8:00", "12:00"], "series": [{"name": "温度", "values": [22, 28]}]}' \
  --chart-type line \
  --output line_chart.svg \
  --font-size 12
```

## Resources

### scripts/generate_chart.py

Python脚本，使用matplotlib生成灰度图表。

**功能**：
- 支持柱状图、折线图、饼图、散点图
- 应用灰度色阶配色
- 支持可配置字号（10-24px）
- 输出SVG矢量图格式

**使用方法**：
```bash
python3 scripts/generate_chart.py \
  --data '{"title": "图表标题", ...}' \
  --chart-type [bar|line|pie|scatter] \
  --output [输出文件路径.svg] \
  --font-size [字号，默认14]
```

**依赖**：
- Python 3.6+
- matplotlib
- numpy

**安装依赖**：
```bash
pip3 install matplotlib numpy
```

## Important Notes

1. **严格保持图表类型** ⚠️ **最重要**：
   - chart-data-extractor识别为柱状图 → 必须生成柱状图
   - chart-data-extractor识别为折线图 → 必须生成折线图
   - **任何图表类型的改变都是严重错误**

2. **字号限制**：
   - 仅支持8种指定字号
   - 默认使用14px
   - 用户未指定时使用默认值

3. **颜色限制**：
   - 仅使用固定的11种色值
   - 不使用彩色或渐变
   - 保持11种色值配色方案
   - 灰阶颜色差异大，已识别

4. **SVG输出**：
   - 所有图表输出为SVG格式
   - SVG可在浏览器中打开
   - 可嵌入到文档或网页中
   - 统一保存到Download文件夹

5. **数据准确性**：
   - 确保JSON数据与原始表格一致
   - 不添加、删除或修改数据点
   - 保持原始数值精度

6. **配合使用**：
   - 必须与chart-data-extractor配合使用
   - 从chart-data-extractor获取"图表类型"信息
   - 验证图表类型的一致性
