# aronhouyu Prompt Repo · 提示词仓库

[![Sponsor](https://img.shields.io/badge/Sponsor-Ko--fi-ff6433?logo=ko-fi&logoColor=white)](https://ko-fi.com/clothlab3d)
[![Buy Me a Coffee](https://img.shields.io/badge/Buy%20Me%20a%20Coffee-support-FFDD00?logo=buy-me-a-coffee&logoColor=black)](https://buymeacoffee.com/clothlab3d)
[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](LICENSE)

**实测可复现的 AI 图片 + 视频提示词**——作者 [@aronhouyu](https://x.com/aronhouyu)。
不是提示词堆：每条带完整提示词、可替换变量、参数、成本，以及真实生产踩过的坑。

[English](README.md) | **简体中文**

## ❤️ 赞助方

> **创始赞助位开放中——$99/月，限 1 家。** 您的 AI 图片/视频工具或 API 出现在仓库顶部横幅 + 画廊站 + 每月 1 条 X 帖。标准赞助 Logo $49/月（限 4 家）。详见 [SPONSORS.md](SPONSORS.md)，或邮件 houyu0729@gmail.com。

## 🔗 我们在用的工具（联盟链接）

- **[Kolbo.AI](https://app.kolbo.ai/?via=aronhouyu)**——本仓库提示词的实测平台（GPT Image 2 效果图、Kling 视频草稿）。通过链接注册，优惠码 `ARONHOUYU`。
  _联盟链接：我们可能获得积分或佣金，你无需额外付费。_

## 🎬 视频提示词

- [动漫打斗](prompts/video/anime-fight/)：红巨人森林之战——88 秒爆款动漫打斗复刻，Kling 4.5，草稿 120 积分/15 秒
- 全部分类见 [`prompts/video/`](prompts/video/)，流水线见 [`workflows/pipeline.md`](workflows/pipeline.md)（低清草稿先行→确认→高清定稿；多段先锁角色设定图；水印=平台名+aronhouyu）

## 🖼️ 图片提示词

68 条风格、7 个商业场景分类，全部实测验证并带我们自己生成的效果图（GPT Image 2 via Kolbo，每张 8 积分）。

- 🛍️ [电商与产品图](prompts/image/ecommerce/)
- 📱 [UGC 真人感](prompts/image/ugc-realism/)
- ⚔️ [动漫动作](prompts/image/anime-action/)
- 🎮 [游戏风](prompts/image/game-style/)
- 🎄 [海报与广告](prompts/image/poster-ads/)
- 👤 [角色一致性](prompts/image/character/)
- 📷 [人像写真](prompts/image/portrait/)

`verified` = 效果图由我们用所列提示词原样生成；公开来源提示词经改写并署名原作者，不复用原图。

原始数据 [`data/image-styles.json`](data/image-styles.json)，画廊站 [`site/`](site/index.html)，投稿规则见 [CONTRIBUTING.md](CONTRIBUTING.md)（只收实测）。

## 许可与联系

代码 MIT；提示词与效果图 CC BY 4.0，可商用保留署名。
X：https://x.com/aronhouyu · 邮箱：houyu0729@gmail.com
