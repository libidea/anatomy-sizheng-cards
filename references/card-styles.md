# 卡片风格定义（30+种）

本文件定义所有可用的卡片视觉风格，每种风格包含完整的CSS参数配置。

## 风格总览

| 编号 | 风格名 | 色调 | 适用场景 | 情绪 |
|------|--------|------|----------|------|
| 01 | 🌸 樱花粉 | 粉色系 | 温馨、感恩 | 温暖 |
| 02 | 🔥 中国红 | 红金系 | 奉献、爱国 | 庄重 |
| 03 | 💙 医者蓝 | 蓝白系 | 专业、信任 | 端庄 |
| 04 | 🌿 自然绿 | 绿色系 | 生命、成长 | 清新 |
| 05 | 🟡 明亮黄 | 黄橙系 | 希望、活力 | 活泼 |
| 06 | 🖤 墨韵黑 | 黑白灰 | 深思、纪念 | 凝重 |
| 07 | 💜 梦幻紫 | 紫色系 | 神秘、探索 | 浪漫 |
| 08 | 🩵 天空蓝 | 浅蓝色系 | 宁静、治愈 | 平和 |
| 09 | 🍁 秋叶红 | 橙红系 | 成熟、收获 | 温暖 |
| 10 | ❄️ 冰雪白 | 白银系 | 纯洁、无私 | 圣洁 |
| 11 | 🏮 国潮风 | 红金+中国元素 | 传统节日、文化自信 | 喜庆 |
| 12 | 📜 书卷气 | 米黄+仿古边框 | 历史、传承 | 典雅 |
| 13 | 🔬 实验室 | 深蓝+网格背景 | 科研、探索 | 理性 |
| 14 | 🏥 洁净医 | 绿白+十字元素 | 医疗、健康 | 专业 |
| 15 | 🎓 学术风 | 藏青+衬线字体 | 教育、学术 | 严谨 |
| 16 | 🌅 晨曦暖 | 暖橙渐变 | 希望、新生 | 向上 |
| 17 | 🌊 海洋深 | 深蓝渐变 | 深邃、包容 | 沉稳 |
| 18 | 🌸 春日樱 | 粉绿渐变 | 青春、生机 | 愉悦 |
| 19 | 🏛️ 博物馆 | 深棕+金色装饰 | 历史、文物 | 厚重 |
| 20 | 🎨 水彩画 | 多色晕染边缘 | 艺术、柔和 | 文艺 |
| 21 | ⭐ 星空梦 | 深蓝+星光点缀 | 梦想、未来 | 梦幻 |
| 22 | 🍀 幸运草 | 绿色+四叶草图案 | 幸运、希望 | 轻快 |
| 23 | 🕊️ 和平鸽 | 白灰+鸽子剪影 | 和平、友爱 | 宁静 |
| 24 | 🔥 烽火岁月 | 暗红+复古纹理 | 革命历史、红色记忆 | 激昂 |
| 25 | 💝 爱心传递 | 红粉+心形元素 | 捐献、志愿 | 温情 |
| 26 | 🧬 DNA螺旋 | 紫蓝+双螺旋纹样 | 遗传、生命科学 | 科技感 |
| 27 | 🫀 心动节律 | 红色+心电图波形 | 心脏、生命节奏 | 动感 |
| 28 | 🧠 智慧之光 | 金黄+脑部轮廓 | 神经、智慧 | 启迪 |
| 29 | 🦾 坚韧骨骼 | 白灰+骨骼线条 | 骨骼、力量 | 刚毅 |
| 30 | 👁️ 视界之光 | 渐变蓝+眼睛图形 | 眼科、视野 | 开阔 |
| 31 | 🌱 生命之树 | 绿棕+树形图案 | 生长、延续 | 生机 |
| 32 | 🏆 荣耀金 | 金色+勋章元素 | 模范、表彰 | 隆重 |

---

## 详细CSS参数

### 01 - 🌸 樱花粉 (sakura-pink)
```css
--card-bg: linear-gradient(135deg, #fff0f5 0%, #ffe4e9 100%);
--card-border: 2px solid #ffb6c1;
--card-radius: 16px;
--title-color: #c41e3a;
--title-font: "'Noto Serif SC', serif";
--body-color: #5d4037;
--accent-color: #ff69b4;
--quote-bg: #fff0f5;
--decorative: "花瓣飘落动画";
```

### 02 - 🔥 中国红 (china-red)
```css
--card-bg: linear-gradient(135deg, #fff8f0 0%, #ffebe0 100%);
--card-border: 3px solid #c41e3a;
--card-radius: 12px;
--title-color: #c41e3a;
--title-font: "'Noto Serif SC', serif; font-weight: bold;";
--body-color: #333333;
--accent-color: #d4af37; /* 金色点缀 */
--quote-bg: linear-gradient(90deg, #fff5e6, transparent);
--decorative: "祥云纹样顶部装饰 + 印章式来源标注";
```

### 03 - 💙 医者蓝 (medical-blue)
```css
--card-bg: linear-gradient(180deg, #f0f7ff 0%, #e8f4fd 100%);
--card-border: 2px solid #1976d2;
--card-radius: 20px;
--title-color: #1565c0;
--title-font: "'Noto Sans SC', sans-serif; font-weight: 600;";
--body-color: #37474f;
--accent-color: #42a5f5;
--quote-bg: #e3f2fd;
--decorative: "医疗十字底部水印 + 脉搏线分隔符";
```

### 06 - 🖤 墨韵黑 (ink-black)
```css
--card-bg: linear-gradient(135deg, #fafafa 0%, #f0f0f0 100%);
--card-border: 1px solid #424242;
--card-radius: 4px;
--title-color: #212121;
--title-font: "'Noto Serif SC', serif; font-weight: bold;";
--body-color: #424242;
--accent-color: #616161;
--quote-bg: #f5f5f5;
--decorative: "水墨山水淡影背景 + 竖排来源";
```

### 11 - 🏮 国潮风 (guochao)
```css
--card-bg: linear-gradient(135deg, #fef0e6 0%, #fce4db 100%);
--card-border: 3px double #c41e3a;
--card-radius: 8px;
--title-color: #c41e3a;
--title-font: "'Ma Shan Zheng', 'Noto Serif SC', cursive; font-size: 1.4em;";
--body-color: #3e2723;
--accent-color: #d4af37;
--quote-bg: rgba(212,175,55,0.1);
--decorative: "中国结/如意纹样边角 + 篆刻风格印章 + 红色流苏";
```

### 12 - 📜 书卷气 (scroll-classic)
```css
--card-bg: #f5f0e1; /* 宣纸色 */
--card-border: 1px solid #d4c4a8;
--card-radius: 2px;
--title-color: #5d4037;
--title-font: "'Noto Serif SC', serif; border-bottom: 2px solid #8d6e63;";
--body-color: #4e342e;
--accent-color: #8d6e63;
--quote-bg: rgba(141,110,99,0.08);
--decorative: "仿古竖条纹侧边 + 印章角标 + 卷轴效果";
```

### 14 - 🏥 洁净医 (hospital-clean)
```css
--card-bg: linear-gradient(180deg, #ffffff 0%, #f1f8e9 100%);
--card-border: 2px solid #4caf50;
--card-radius: 24px;
--title-color: #2e7d32;
--title-font: "'Noto Sans SC', sans-serif;";
--body-color: #455a64;
--accent-color: #66bb6a;
--quote-bg: #e8f5e9;
--decorative: "绿色十字图标 + 心电图平波底线 + 圆润卡片阴影";
```

### 24 - 🔥 烽火岁月 (revolutionary-red)
```css
--card-bg: linear-gradient(135deg, #fbe9e7 0%, #ffccbc 100%);
--card-border: 3px solid #bf360c;
--card-radius: 6px;
--title-color: #bf360c;
--title-font: "'Noto Serif SC', serif; font-weight: bold; letter-spacing: 2px;";
--body-color: #3e2723;
--accent-color: #e64a19;
--quote-bg: rgba(230,74,25,0.05);
--decorative: "五角星元素 + 红色飘带 + 复古纸张纹理 + 红军风格标题";
```

### 32 - 🏆 荣耀金 (honor-gold)
```css
--card-bg: linear-gradient(135deg, #fffde7 0%, #fff9c4 50%, #fff59d 100%);
--card-border: 3px solid #ffa000;
--card-radius: 12px;
--title-color: #e65100;
--title-font: "'Noto Serif SC', serif; font-weight: bold;";
--body-color: #424242;
--accent-color: #ffc107;
--quote-bg: linear-gradient(90deg, rgba(255,193,7,0.2), transparent);
--decorative: "金色麦穗边框 + 勋章图标 + 丝带装饰 + 星光闪烁效果";
```

## 尺寸规格

| 尺寸标识 | 宽度 | 高度 | 适用场景 |
|----------|------|------|----------|
| small | 300px | 400px | 社交媒体分享 |
| medium | 400px | 550px | 标准卡片（推荐） |
| large | 600px | 800px | 展示打印 |
| portrait-tall | 450px | 700px | 手机壁纸 |
| landscape-wide | 700px | 450px | PPT内嵌 |

## 卡片结构布局

每张卡片包含以下区域（从上到下）：

```
┌─────────────────────────────┐
│  ┌─ 风格装饰条/图案 ─┐     │  ← 顶部装饰区
│  │                     │     │
│  │   🏷️ 解剖学名词标签   │     │  ← 术语标签
│  │                     │     │
│  │   卡片主标题          │     │  ← 标题区
│  │                     │     │
│  │  ┌───────────────┐  │     │
│  │  │               │  │     │
│  │  │   插图/图标    │  │     │  ← 图文区
│  │  │               │  │     │
│  │  └───────────────┘  │     │
│  │                     │     │
│  │   故事正文内容        │     │  ← 故事区
│  │   （200-400字）      │     │
│  │                     │     │
│  │   ────────────      │     │  ← 分隔线
│  │                     │     │
│  │   💡 思政要点        │     │  ← 要点提炼
│  │                     │     │
│  │   "引用名言"         │     │  ← 名言区
│  │                     │     │
│  │  ┌───────────────┐  │     │
│  │  │ 📎 来源：xxx    │  │     │  ← 来源区
│  │  │ 🔗 URL链接      │  │     │
│  │  └───────────────┘  │     │
│  └─ 底部装饰条/图案 ──┘     │  ← 底部装饰
└─────────────────────────────┘
```
