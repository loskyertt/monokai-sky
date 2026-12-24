# Monokai Sky

<div align="center">

![Monokai Sky](images/icon.png)

**一款基于 Monokai 风格深度定制的 VS Code 暗色主题**

在保留 Monokai 经典配色的基础上优化语法高亮层次，带来更舒适的编码体验。

</div>

## 预览

| Monokai Sky (Classic) | Monokai Sky (Ristretto) |
| :---: | :---: |
| ![Monokai Sky Classic](images/preview-classic.png) | ![Monokai Sky Ristretto](images/preview-ristretto.png) |

## 特性

- 🎨 **两个精心调校的变体**
  - **Classic** —— 贴近 Monokai 原味的经典配色（暖灰底 `#2d2a2e`）
  - **Ristretto** —— 更浓郁的暖调暗色（深咖啡底 `#2c2525`）
- ✨ **优化的语法高亮**，层次分明、长时间编码不易疲劳
- 🖥️ 支持 VS Code `^1.100.0`

## 安装

### 从 VS Code 扩展市场安装（推荐）

1. 打开 VS Code
2. 按 `Ctrl+Shift+X` 打开扩展面板
3. 搜索 **Monokai Sky** 并点击安装
4. 按 `Ctrl+K Ctrl+T` 选择 `Monokai Sky(Classic)` 或 `Monokai Sky(Ristretto)`

### 从 VSIX 文件本地安装

如果已有打包好的 `.vsix` 文件：

- **图形界面**：扩展面板右上角 `···` 菜单 → `从 VSIX 安装...`
- **命令行**：

  ```bash
  code --install-extension monokai-sky-<version>.vsix
  ```

## 许可证

[MIT](LICENSE)

---

## 开发文档

以下内容已迁移至 [DEVELOPING.md](docs/DEVELOPING.md)，面向想要了解或参与本项目的开发者：

- 从零创建主题扩展（Yeoman 脚手架）
- 自定义主题配色、本地调试与预览
- 使用 vsce 打包与发布到 VS Code 市场
- 项目结构说明与相关资源
