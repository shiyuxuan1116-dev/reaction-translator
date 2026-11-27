# Antigravity 悬停助手

在 Mac 上照常打开 Antigravity，把鼠标停在桌面按钮或右侧编辑器的图标上，旁边就会出现中文说明。助手单独安装，保留 Google 客户端的原签名。地区设置和账号服务资格由 macOS 与 Google 管理。

**[下载桌面版 6.3（Apple Silicon 源码安装包）](https://github.com/shiyuxuan1116-dev/reaction-translator/releases/download/desktop-v6.3/Antigravity-Hover-6.3-macOS-arm64.zip)** · [安装说明](#安装) · [查看此版发布记录与 SHA-256](https://github.com/shiyuxuan1116-dev/reaction-translator/releases/tag/desktop-v6.3)

桌面悬停适用于 Apple Silicon、macOS 14 及以上。你也可以单独安装聊天命令 `/ui-zh`，发截图或粘贴标签文字获取逐项解释。

- **反重力更新后，通常不用重装助手。** 词库和助手放在客户端外面，官方更新不会覆盖它们。新版反重力启动并进入前台后，助手会读取版本，自动检查桌面和右侧面板的代表控件。这个自检会随客户端启动；助手自身的新版本仍按下文的升级步骤安装。
- **新标签可以当场翻译。** 助手先查随安装包保存在本机的 5,080 条社区英中词条。遇到词库里没有、但能从界面读出英文的新按钮，就用本机模型尝试翻译；图标用途拿不准时，可以就地填写中文或跳过。日常翻译无需 API 密钥、云端令牌或单独的翻译许可证。反重力自身的登录、订阅和地区限制仍由 Google 管理。
- **修复了实际使用中的三个问题。** 中文气泡曾在文字不变时反复重画，现在会复用；缩小窗口或切换软件时，气泡会收起；右侧文件图标原先只提示「获取缺失的图片说明」，现在会告诉你点它能打开文件列表。

## 实际使用效果

**桌面 · 看懂英文按钮。** 鼠标停在左侧的 **New Conversation** 上，旁边会显示「新建会话」。

![反重力桌面实拍：指针停在 New Conversation 按钮上，旁边出现“新建会话”的中文气泡。](desktop-new-conversation.png)

**右侧编辑器 · 看懂图标用途。** 鼠标停在测试文件 `demo.txt` 前的小图标上，助手会说明点它能做什么：「打开文件列表，选择要查看的文件。」

![反重力右侧编辑器实拍：指针停在文件路径的小图标上，气泡显示“打开文件列表，选择要查看的文件。”](editor-file-menu.png)

## 能翻译哪些语言？

当前支持 **英文界面 → 简体中文解释**。Antigravity 词典有 **5,080** 条去重词条，未收录的英文标签可以交给本机英译中模型处理。已是中文的标签可直接显示。没有文字的图标优先按控件标识和所在区域判断用途，仍有歧义时，可以填写中文或跳过。有稳定标识的答案可跨次使用，其余仅在当前会话记住。

当前版本没有语种切换。扩展日语、法语等源语言需要对应的界面词典、语言识别与翻译模型。要输出其他语言，还要调整中文结果校验、图标解释和助手自身的界面文案。

## 安装

编译目标为 macOS 14 及以上。实测环境为 Apple Silicon、macOS 26.2、Antigravity 2.35.2。此安装方案使用原生 arm64 Python 3.11、预编译推理依赖和 Apple 命令行开发工具。Windows 和 Intel Mac 没有对应的安装包。

**1. 准备开发工具和 Python。** 在「终端」中运行以下命令，等待 Apple 的安装窗口完成。已经装过命令行工具的机器可直接继续。[Apple 安装说明](https://developer.apple.com/documentation/xcode/installing-the-command-line-tools/)

```bash
xcode-select --install
```

如尚未安装 Homebrew，先按其官网提供的安装方式完成设置。然后在终端运行以下命令。已有原生 arm64 Python 3.11 的用户可直接进入下一步。[Homebrew 官网](https://brew.sh/) · [Python 3.11 软件包](https://formulae.brew.sh/formula/python@3.11)

```bash
eval "$(/opt/homebrew/bin/brew shellenv)"
brew install python@3.11
python3.11 -c 'import platform; print(platform.machine())'
```

最后一行应显示 `arm64`。

**2. 下载并安装。** 下载并解压 [桌面悬停助手 6.3 源码安装包](https://github.com/shiyuxuan1116-dev/reaction-translator/releases/download/desktop-v6.3/Antigravity-Hover-6.3-macOS-arm64.zip)。如果解压到了「下载」，在终端运行以下命令。安装器从源码构建助手，首次联网下载约 67 MiB 的英译中模型和锁定版本的依赖，并在安装前校验文件摘要和本机推理结果。

```bash
cd "$HOME/Downloads/Antigravity-Hover-6.3"
bash scripts/install.sh
```

若 Python 安装在其他位置，最后一行可改为 `PYTHON311=/绝对路径/python3.11 bash scripts/install.sh`。日后请保留这个解释器。安装器遇到已有的同名助手或服务会停止，请先查看下面的升级说明。

本项目是独立的社区工具。安装器保留 Google 客户端的原版签名。为兼容已有安装，助手在系统设置中的名称是 **HyperFrames 中文助手**。

**3. 开启辅助功能。** 打开「系统设置 → 隐私与安全性 → 辅助功能」，启用「HyperFrames 中文助手」。如果列表里还没有它，点「＋」，按 `⌘⇧G`，输入 `~/Applications/HyperFrames 中文助手.app` 并选中。此权限用于读取鼠标指向的控件。

**4. 开始使用。** 打开原来的 Antigravity，把鼠标停在 Settings 按钮或右侧文件标签上。应当看到中文。切到 Finder、最小化 Antigravity 或把指针移到窗口外，气泡会收起。

**可选：识别无名称图标的形状。** 在终端运行下面的命令，再按 macOS 提示在「隐私与安全性 → 录屏与系统录音」允许同一个助手，并按提示重新打开。此模式只截取当前反重力窗口中小图标的区域，在内存中比对形状。普通英文按钮的翻译只需辅助功能权限。

```bash
open -n -a "$HOME/Applications/HyperFrames 中文助手.app" --args --enable-local-icon-vision
```

## 检查安装

```bash
APP="$HOME/Applications/HyperFrames 中文助手.app"
codesign --verify --strict "$APP"
"$APP/Contents/MacOS/ChineseHelper" --verify-dictionary
"$APP/Contents/MacOS/ChineseHelper" --verify-icons
launchctl print "gui/$(id -u)/local.antigravity.hover-autostart"
```

词典检查应包含 `antigravity=5080 checks=true`，图标检查应有 `iconChecks=16/16`。若授权开着却没有提示，先确认鼠标位于前台 Antigravity 的可见区域。重新构建会改变助手的本地签名。遇到旧授权失效时，只在相应权限列表中移除「HyperFrames 中文助手」，重新添加当前这一份，再重启助手。权限应授予助手本身。

## 本版已修复

| 原来遇到的问题 | 修复后的表现 |
| --- | --- |
| 气泡出现后重复刷新，移动鼠标时交互发涩 | 指针停稳后才查控件，文字和位置不变时复用现有浮窗。滚动或拖动时普通提示会收起。 |
| 缩小窗口后提示盖在其他软件上 | 指针位置和整块浮窗都须位于反重力可见区域。移出、被其他窗口遮住、切换应用或最小化时收起。 |
| 右侧文件图标只提示「获取缺失的图片说明」 | 从图标所属的文件路径菜单判断用途，显示「打开文件列表，选择要查看的文件。」 |
| 无名称按钮容易误译，同形图标容易套用别处答案 | 优先读取操作标识；用途有歧义时就地确认，保存时结合控件和上下文。 |
| 每次都要单独启动助手，Dock 多出图标 | 后台服务监听反重力的启动和退出，日常沿用原图标。 |

**本机测速。** 在同一台 Mac、同一个按钮上，每版测五次，从指针移入到气泡可见的中位时间从 6.2 的 **475 ms** 降到已安装 6.3 的 **255 ms**。这是一次对照测量，其他机器、控件和首次离线翻译的延迟可能不同。

## 词典、模型与隐私

- 实际使用的 Antigravity 英中对照在 [Resources/antigravity.tsv](glossary.tsv)。每行由英文标签、一个制表符和中文说明组成。其余 TSV 是助手保留的桌面和编辑器词表。当前后台悬停针对 Antigravity。
- Antigravity 词表取自 qqxpee/antigravity2-cn 的固定提交，本仓库保留了原作者的 MIT 声明。安装器使用本项目的后台助手，无需运行上游补丁脚本。[上游版本](https://github.com/qqxpee/antigravity2-cn/tree/a28dbbb41f7a0b916db6886754c68c4636272ff1) · [词库许可](LICENSE)
- 离线模型是 Argos English → Chinese 1.9，源自 Jörg Tiedemann 和 Santhosh Thottingal 的 OPUS-MT，模型原包标注 CC BY 4.0。安装时保留模型说明和依赖包的许可文件。[模型原包](https://argos-net.com/v1/translate-en_zh-1_9.argosmodel) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) · 安装包内的 `scripts/prepare-engine.sh`
- 安装完成后，翻译和图标匹配均在本机运行。确认过的图标解释和学习词条存于当前用户的助手偏好设置中。仓库只提供程序和通用词典。

## 升级与卸载

由本安装包安装的版本，可在解压目录执行以下命令卸载。它会停止后台服务，把助手移入废纸篓，并保留已经学习的词条。

```bash
bash scripts/uninstall.sh
```

升级时先退出 Antigravity，在原解压目录运行卸载脚本，再下载并解压新版，从新版目录运行 `bash scripts/install.sh`，随后检查系统授权。手工安装的旧版缺少安装记录，脚本会提示并停止。这种情况可先用下面的命令仅构建到一个新的目录，比较版本，避免覆盖正在使用的助手。

```bash
bash scripts/install.sh --build-only "$PWD/reaction-build-6.3"
```

## 安装 `/ui-zh`

在 macOS 终端运行以下两行即可把 Skill 安装到 Antigravity 的全局技能目录。需要 Git，独立查词命令使用 Python 3。

```sh
mkdir -p "$HOME/.gemini/config/skills"
git clone https://github.com/shiyuxuan1116-dev/reaction-translator.git "$HOME/.gemini/config/skills/ui-zh"
```

打开 Antigravity 的新对话，输入 `/ui-zh`，附上界面截图或粘贴按钮英文。回复显示在聊天窗口。如需更新，在终端运行 `git -C "$HOME/.gemini/config/skills/ui-zh" pull --ff-only`。

本项目随附 qqxpee 的 5,080 条英简界面词条。这是开源社区词库，安装后保存在本机，与 macOS 自带的「词典」应用无关。本地查词无需 API Key；截图解读使用当前 Antigravity 模型，受账号、网络及模型额度影响。单凭截图不能确认用途的图标会标为待确认。

[上游词典版本](https://github.com/qqxpee/antigravity2-cn/tree/a28dbbb41f7a0b916db6886754c68c4636272ff1) · [Google 的 Skill 安装与调用说明](https://antigravity.google/docs/skills)

