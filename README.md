# 🫀 anatomy-sizheng-cards — 解剖学课程思政小卡片生成技能

> 将医学解剖学知识点与思想政治教育有机结合，通过权威来源真实素材，生成精美可收藏的思政教育卡片。

[![Skill](https://img.shields.io/badge/WorkBuddy-Skill-blue)](https://www.codebuddy.cn)
[![Styles](https://img.shields.io/badge/卡片风格-32种-green)](references/card-styles.md)
[![Formats](https://img.shields.io/badge/输出格式-HTML%20%7C%20PNG%20%7C%20PDF-orange)]()

---

## ✨ 功能特点

- **权威来源优先** — 所有故事素材均来自政府/事业单位官网（gov.cn、people.com.cn、xinhuanet.com 等），严禁编造
- **8大思政主题** — 奉献精神 / 智慧探索 / 坚韧不拔 / 光明希望 / 生命守护 / 大爱无疆 / 科学求实 / 传承创新
- **32种卡片风格** — 樱花粉、中国红、医者蓝、国潮风、洁净医、学术风等（详见 [card-styles.md](references/card-styles.md)）
- **5种尺寸规格** — small(300×400) / medium(400×550) / large(600×800) / portrait-tall / landscape-wide
- **3种输出格式** — HTML页面 / PNG高清图片（2x渲染） / PDF文档
- **关键词智能映射** — 自动将解剖学术语归类到对应思政主题方向

## 📁 目录结构

```
anatomy-sizheng-cards/
├── README.md                          ← 本文档
├── SKILL.md                           ← 技能主文件：定义与工作流程
│
├── references/                        ← 参考资料库
│   ├── sources.md                     ← 权威来源清单（政府/医疗/媒体）
│   ├── card-styles.md                 ← 32种卡片风格CSS参数
│   ├── anatomy-keywords.md            ← 解剖学关键词→8大思政主题映射表
│   └── story-examples.md              ← 6条已验证示例故事（含来源URL）
│
├── scripts/
│   └── card_generator.py              ← HTML→PNG/PDF转换脚本（Playwright）
│
└── assets/
    └── templates/
        └── card-template.html         ← 卡片HTML模板（含Mustache变量）
```

## 🚀 快速开始

### 触发方式

使用以下任一触发词即可激活本技能：

| 触发词 | 说明 |
|--------|------|
| `解剖学思政卡片` | 标准触发 |
| `医学思政小故事` | 生成故事为主 |
| `课程思政卡片` | 教学场景 |
| `解剖学思政教育` | 正式表述 |
| `sizheng-card` | 英文简写 |
| `anatomy-cards` | 英文全称 |

### 工作流程（7步）

```
用户输入（解剖学名词/文档）
        ↓
  ① 提取解剖学关键词
        ↓
  ② 同义词扩展 + 思政主题分类
        ↓
  ③ 网络权威检索（WebSearch + WebFetch）
        ↓
  ④ 确认卡片数量 / 风格 / 尺寸 / 格式
        ↓
  ⑤ 生成结构化卡片内容
        ↓
  ⑥ 渲染输出（HTML → PNG/PDF）
        ↓
  ⑦ 交付结果
```

详细步骤见 [SKILL.md](SKILL.md)。

### 使用示例

```
输入：
  "请为'脊神经'生成4张思政卡片，使用洁净医风格，
   输出HTML+PNG+PDF三种格式"

输出（位于 sizheng-cards-output/）：
  ├── index.html                          ← 索引总览页
  ├── card_01_zhang_haidi.html            ← 第1张卡片
  ├── card_02_tang_zhanxin.html           ← 第2张卡片
  ├── card_03_neural_interface.html       ← 第3张卡片
  ├── card_04_kang_zhiying.html           ← 第4张卡片
  ├── png/                                ← 高清PNG图片（2x渲染）
  │   ├── card01_zhang_haidi.png
  │   ├── card02_tang_zhanxin.png
  │   ├── card03_neural_interface.png
  │   └── card04_kang_zhiying.png
  └── pdf/
      └── 脊神经思政卡片集_全部4张.pdf     ← 合并PDF文档
```

## 🎨 卡片风格一览

### 推荐风格速查

| 场景 | 推荐风格 | 编号 |
|------|----------|------|
| 医疗健康 | 🏥 洁净医 / 💙 医者蓝 | 14, 03 |
| 爱国奉献 | 🔥 中国红 / 🏮 国潮风 | 02, 11 |
| 励志康复 | 🦾 坚韧骨骼 / 🌅 晨曦暖 | 29, 16 |
| 科研探索 | 🔬 实验室 / 🧠 智慧之光 | 13, 28 |
| 感恩温暖 | 💝 爱心传递 / 🌸 樱花粉 | 25, 01 |
| 学术教学 | 🎓 学术风 / 📜 书卷气 | 15, 12 |
| 革命历史 | 🔥 烽火岁月 | 24 |
| 表彰模范 | 🏆 荣耀金 | 32 |

完整32种风格的CSS参数见 [card-styles.md](references/card-styles.md)。

## 🧬 关键词→主题映射

每个解剖学关键词自动归入8大思政主题之一：

| 主题 | 代表器官 | 思政方向 |
|------|----------|----------|
| 🫀 奉献精神 | 心脏、血液、骨髓 | 无偿献血、器官捐献 |
| 🧠 智慧探索 | 大脑、神经元、脊髓 | 科学家精神、科研攻关 |
| 🦴 坚韧不拔 | 骨骼、脊柱、肌肉 | 康复励志、残疾人自强 |
| 👁️ 光明希望 | 眼睛、角膜、晶状体 | 角膜捐献、防盲治盲 |
| 🫁 生命守护 | 肺、气管、膈肌 | 抗疫精神、公共卫生 |
| ✋ 大爱无疆 | 手、皮肤、面部 | 移植医学、医者仁心 |
| 🔬 科学求实 | 细胞、染色体、组织 | 科研诚信、实验精神 |
| 🌱 传承创新 | 胚胎、遗传、发育 | 中西医结合、伦理思考 |

完整映射表见 [anatomy-keywords.md](references/anatomy-keywords.md)。

## 📰 权威来源体系

### 来源层级

| 层级 | 类型 | 示例域名 |
|------|------|----------|
| 一级 | 政府官方网站 | gov.cn, moe.gov.cn, nhc.gov.cn, xuexi.cn |
| 二级 | 医疗卫生机构 | redcross.org.cn, cma.org.cn, cmdp.org.cn |
| 三级 | 权威媒体教育板块 | cctv.com, jyb.cn, scienet.cn |

### 内容真实性规则

- ⛔ **严禁编造** — 故事必须来自可验证的权威来源
- ✓ **必须标注来源** — 每张卡片包含标题、发布单位、URL
- ✓ **时效性要求** — 优先选择10年内发布的内容
- ✓ **科学准确性** — 解剖学描述必须科学准确

完整来源清单和搜索策略见 [sources.md](references/sources.md)。

## 🔧 技术实现

### 渲染管线

```
结构化数据（JSON）
    ↓ 注入模板
HTML卡片（Mustache模板渲染）
    ↓ Puppeteer / Playwright
├── PNG图片（viewport + deviceScaleFactor: 2）
└── PDF文档（printBackground: true）
```

### 依赖环境

```bash
# Node.js 依赖（推荐，用于HTML→PNG/PDF）
npm install puppeteer

# Python 备选方案
pip install playwright && playwright install chromium
```

### 脚本用法

```bash
# 使用 Python 转换脚本
python scripts/card_generator.py \
    --input <html目录> \
    --output <输出目录> \
    --format all \                    # png | pdf | all
    --size medium \                   # small | medium | large | portrait-tall | landscape-wide
    --style hospital-clean            # 风格名称
```

## 📋 卡片内容结构

每张卡片包含以下字段：

| 字段 | 说明 |
|------|------|
| `title` | 卡片标题（吸引眼球） |
| `anatomy_term` | 关联的解剖学名词 |
| `theme` | 思政主题（8选1） |
| `story` | 故事正文（200-400字） |
| `moral` | 思政要点提炼（1-2句） |
| `source` | 来源信息（标题+单位+URL） |
| `quote` | 金句引用 |
| `related_terms` | 相关术语 |

## 📌 示例故事库

技能内置6条已验证的示例故事：

| # | 解剖学术语 | 主题 | 人物 |
|---|-----------|------|------|
| 1 | 心脏 | 🫀 奉献精神 | 冯世根（献血300次） |
| 2 | 角膜 | 👁️ 光明希望 | 6岁角膜捐献女童 |
| 3 | 脊柱/脊髓 | 🦴 坚韧不拔 | 张雪梅（轮椅篮球） |
| 4 | 肺/支气管 | 🫁 生命守护 | 钟南山（抗疫） |
| 5 | 大脑/神经元 | 🧠 智慧探索 | 屠呦呦（青蒿素） |
| 6 | 手/掌骨 | ✋ 大爱无疆 | 陈中伟（断肢再植） |

完整故事文本和来源URL见 [story-examples.md](references/story-examples.md)。

## ⚠️ 注意事项

1. **内容审核** — 聚焦医德医风、科学精神、人道主义、生命教育等普世价值
2. **图片来源** — 使用权威来源公开图片或SVG矢量绘制
3. **医学准确性** — 涉及解剖学描述的部分必须科学准确
4. **多样性** — 同一主题下尽量提供不同角度的故事
5. **来源更新** — 权威来源网站可能变化，需定期验证URL可达性

## 📊 输出示例截图

首次实战以「脊神经」为关键词生成了4张卡片：

| # | 标题 | 主题 | 来源 |
|---|------|------|------|
| 1 | 脊神经的钢铁意志——张海迪的逆袭人生 | 🦴 坚韧不拔 | 中国残联 cdpf.org.cn |
| 2 | 从受助到助人——唐占鑫与"希望之家" | 🫀 奉献精神 | 中国残疾人联合会 |
| 3 | 全球首例！中国脊神经接口技术让四肢截瘫者重新行走 | 🧠 智慧探索 | 观察者网 guancha.cn |
| 4 | 20年康复路——康枝英从"终生卧床"到站立 | 🦴 坚韧不拔 | 澎湃新闻 thepaper.cn |

**输出规格**：🏥洁净医风格 · large尺寸(600×800) · HTML+PNG+PDF · 2x高清渲染

## 📄 License

本项目为 WorkBuddy 自定义技能，仅供教育和学术研究使用。

## 🤝 贡献指南

欢迎贡献新的：
- 权威故事素材（需附带来源URL）
- 卡片风格样式
- 解剖学关键词映射关系

---

<div align="center">
  <p>
    <strong>Anatomy SiZheng Cards</strong> · 思政教育与医学人文的交汇点
  </p>
  <p style="color: #888; font-size: 0.85em;">
    Made with ❤️ for WorkBuddy · 所有故事均来自权威来源 · 内容真实可追溯
  </p>
</div>
