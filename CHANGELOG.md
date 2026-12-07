# Changelog

本文件记录所有用户可感知的变更。格式遵循 [Keep a Changelog](https://keepachangelog.com/zh-CN/1.1.0/)，版本号遵循 [语义化版本](https://semver.org/lang/zh-CN/)。

## [1.3.0] - 2026-12-08

### 新增

- 新增完整英文主页 `README.en.md`，与中文主页逐节镜像。
- 中英文主页头部新增版本号与语言切换入口。

### 变更

- 主页版本升级至 `v1.3.0`，统一中英文项目说明、仓库索引与文档入口。

## [1.2.0] - 2026-12-08

### 变更

- 重设计 GitHub 个人主页，新增品牌横幅、技术栈徽章、精选公开项目、GitHub 统计、连续贡献与贪吃蛇贡献图。
- 仓库索引仅保留公开项目，移除所有私人仓库的名称、链接与说明。
- 清理公开文档中的私人项目名称，改用通用描述。

### 新增

- 新增 `assets/banner.svg` 响应式主页横幅。
- 新增自动生成贪吃蛇贡献图的 GitHub Actions 工作流。
- 新增 `scripts/generate_profile_assets.py` 与定时工作流，仅根据公开仓库生成本地 GitHub 统计和主要语言 SVG，避免第三方统计服务失效导致破图。

### 修复

- 统计资产工作流改用公开用户接口，兼容 GitHub Actions 集成令牌权限。
- 贪吃蛇贡献图改用 jsDelivr，避免 raw.githubusercontent.com 对浅色 SVG 返回 404。

## [1.1.0] - 2026-10-22

### 新增

- 新增 `docs/DOCS-STYLE.md`，发布《Neriah 仓库文档风格规范 v1.1》正式版。
- 新增 `docs/templates/README.zh.md`、`docs/templates/README.en.md`、`docs/templates/CHANGELOG.md` 三个可复制模板。
- 新增本 CHANGELOG。
- README 新增技术方向、7 个自有仓库索引、Fork 区与文档索引。

### 变更

- README 由个人问候语改为「H1 + 简介 + 技术方向 + 仓库索引」结构，标题移除 emoji。

### 修复

- 失效链接：`./YesPlayMusic`、`./Web` 改为绝对 URL；`./PICTURE` 经 GitHub API 确认为 404，已从索引移除并注明。
