# 静界 · Jing-Jie

> 一款颜值在线的 Windows 桌面番茄钟 —— 双模式计时、8 种可叠加白噪音、本地 MP3 播放器。

![License](https://img.shields.io/badge/License-MIT-ffb454?style=flat-square)
![Platform](https://img.shields.io/badge/Platform-Windows%2010%2F11-0e4a6b?style=flat-square)
![Framework](https://img.shields.io/badge/Tauri-2.0-8f7bff?style=flat-square)
![Size](https://img.shields.io/badge/Size-~3MB-ff8a5c?style=flat-square)
![Release](https://img.shields.io/github/v/release/Nro-UwU/Jing-Jie?style=flat-square&color=ffc46b)

![界面预览](docs/preview.png)

## ✨ 功能

### ⏱ 计时器
- **双模式**：倒计时 / 正计时，一键切换
- **±5 分钟**：随时加减，运行中调整也不会跳秒
- **快捷预设**：15 / 25 / 45 / 60 分钟
- **完成提醒**：钟声 + 提示，自动统计「今日完成轮数 / 今日专注分钟 / 累计轮数」，本地持久化
- **快捷键**：`Space` 开始 / 暂停 · `R` 重置 · `↑` `↓` 加减 5 分钟

### 🌧 环境声音
全部由 Web Audio API 实时合成，**无需任何音频文件**，可任意多轨叠加混音：

| 声音 | 特点 |
|---|---|
| 白噪音 | 均匀稳定的屏蔽噪声 |
| 雨声 | 雨幕 + 随机水滴打击 |
| 雷雨 | 雨声 + 随机远雷轰鸣 |
| 海浪 | 缓慢起伏的浪涌 |
| 溪流 | 高频流动的潺潺水声 |
| 篝火 | 低频火焰 + 随机噼啪爆裂 |
| 风声 | 缓慢摆动的气流 |
| 森林 | 风声 + 随机鸟鸣 |

每路独立淡入淡出开关，主音量实时调节并记忆。

### 🎵 音乐播放器
- 点击选择或**拖拽导入** `.mp3`（亦支持 wav / m4a / ogg / flac）
- 播放列表显示曲名与时长，正在播放的曲目带跳动频谱
- **顺序播放 / 随机播放 / 单曲循环** 三档切换
- 上一首 / 播放暂停 / 下一首，进度条点击跳转
- 独立音量，单曲可移除

### 🎨 界面
- 深色玻璃拟态 + 极光渐变背景 + 颗粒噪点
- 全套 SVG 描边图标，跨平台显示一致
- 响应式布局，宽屏双栏、窄屏单栏

## 📥 下载

前往 [**Releases**](https://github.com/Nro-UwU/Jing-Jie/releases/latest) 下载 `JingJie.exe`，双击即可运行，**免安装、免依赖**。

> 运行环境：Windows 10 / 11 自带的 **WebView2 Runtime**（系统通常已内置）。
> 若使用的是精简版系统，请先安装一次 [Microsoft Edge WebView2 Runtime](https://developer.microsoft.com/microsoft-edge/webview2/)。

## 🛠 从源码构建

前置要求：Node.js ≥ 18、Rust ≥ 1.77、Visual Studio Build Tools（MSVC）、WebView2 Runtime。

```bash
cd app
npm install          # 首次需要
npm run build        # 产出 src-tauri/target/release/jingjie.exe
```

开发调试：

```bash
cd app
npm run dev          # 热重载窗口
```

## 📁 目录结构

```
.
├── app/
│   ├── dist/
│   │   └── index.html     # 前端源码（单文件，零依赖）
│   ├── src-tauri/         # Tauri 壳（Rust）
│   │   ├── src/main.rs
│   │   ├── tauri.conf.json
│   │   └── icons/         # 应用图标
│   ├── make_icon.py       # 图标生成脚本
│   └── package.json
├── docs/
│   └── preview.png
├── LICENSE
└── README.md
```

## 🔧 技术栈

| 层 | 技术 |
|---|---|
| 桌面外壳 | Tauri 2 + WebView2 |
| 前端 | 原生 HTML / CSS / JavaScript（单文件，无框架） |
| 音频 | Web Audio API 程序化合成 + `<audio>` 元素 |
| 持久化 | localStorage |

## 📄 License

[MIT](LICENSE) © 2026 Nro-UwU

---

### English

**Jing-Jie** is a polished Windows desktop Pomodoro timer built with Tauri 2. It ships with two timer modes (countdown / count-up), eight procedurally generated ambient sounds (rain, thunderstorm, waves, stream, fire, wind, forest, white noise) that can be layered and mixed, and a local MP3 player with sequential / shuffle / repeat-one modes. Download the portable executable from [Releases](https://github.com/Nro-UwU/Jing-Jie/releases/latest) — no installation required.
