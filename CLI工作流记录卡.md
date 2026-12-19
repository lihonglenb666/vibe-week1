# CLI 工作流记录卡（第 11 讲作业）

- 学生：李宏乐（物联网工程 2502）
- 项目：`C:\Users\LHL\Desktop\vibe-week1`（课业簿 · 课程作业单）
- 工具：Claude Code v2.1.310 · Windows PowerShell 5.1
- 模型接入路线：**免费模型直连**（DeepSeek Anthropic 兼容端点）
- 记录日期：2026-12-19

---

## 一、工作流记录表

| # | 步骤 | 命令原文 | 预期结果 | 实际证据 |
|---|---|---|---|---|
| 0 | **存档** | `git status --short` <br> `git log --oneline -3` | 工作区干净；有可回退的历史提交 | 输出为空（无未提交改动）；最近提交 `9833597 feat: 名片页 v1 四区域布局 + 手机适配` |
| 1 | **安装** | `irm https://claude.ai/install.ps1 \| iex` <br> `claude --version` | 打印版本号 | `2.1.310 (Claude Code)` |
| 2 | **启动** | `cd "C:\Users\LHL\Desktop\vibe-week1"` <br> `claude` | 进入 TUI，标题栏显示项目路径 | 标题栏显示 `~\Desktop\vibe-week1` |
| 3 | **接模型** | `setx ANTHROPIC_BASE_URL "https://api.deepseek.com/anthropic"` <br> `setx ANTHROPIC_AUTH_TOKEN "sk-***"` <br> `setx ANTHROPIC_MODEL "deepseek-flash"` <br> `/status` | `/status` 显示 `deepseek-flash` | ✅ 标题栏 `deepseek-flash · API Usage Billing`；发「你好」得到回复，且能说出当前分支 `main` 与最近提交，证明读到了项目上下文 |
| 4 | **初始化** | `/init` | 生成 `AGENTS.md` | ⬜ **未执行**，改用手写替代：已手写 `AGENTS.md`（8 节：项目概览/目录/数据与存储/代码约定/禁止事项/汇报要求/验证方式/Git 约定）并提交 `e4d202e docs: 新增 AGENTS.md 项目规则` |
| 5 | **解释（Plan 只读）** | `请阅读 @index.html，解释页面分区结构，5 句话以内，不要修改任何文件` | 只输出解释，不产生 Diff | ⬜ 待做 |
| 6 | **改造（受控执行）** | `请在 index.html 页脚加一行「© 2026 李宏乐」，只改这一个文件，改完展示 diff` | 只改 1 个文件，Diff 可读 | ⬜ 待做 |
| 7 | **验证三关** | `git status --short` `git diff` <br> 浏览器 F5 手测 | 改动文件与任务范围一致；功能正常；控制台无红字 | ⬜ 待做 |
| 8 | **回退演练** | `/undo` <br> `git status --short` | 回到改造前状态 | ⬜ 待做 |
| 9 | **重执行 + 固化** | 重发步骤 6 的提示词 <br> `git add -A` `git commit -m "feat: ..."` | 重做成功并留下提交 | ⬜ 待做（步骤 6-9 未完成） |

> 说明：步骤 0–3 已完成并留有证据，步骤 4 用手写规则文件替代（第 12 讲明确“沿用 AGENTS.md 也算”），步骤 5–9 尚未执行，执行后补填证据列。

---

## 二、失败记录（课程要求至少 1 条，本次共 3 条）

### 失败 1：`400 Model does not exist`
- **现象**：`/status` 显示 `deepseek-chat`，发消息报 `API Error: 400 Model does not exist`
- **原因**：`deepseek-chat` 是旧别名，已于 2026-07-24 停用，当前有效模型名为 `deepseek-flash` 与 `deepseek-v4-pro`
- **处理**：`setx ANTHROPIC_MODEL "deepseek-flash"`，新窗口重启
- **教训**：模型名不是永久不变的，接第三方模型前先去官方文档核一遍当前模型列表

### 失败 2：配置被 CC Switch 覆盖，又报 400
- **现象**：换成 `deepseek-flash` 后仍 400，标题栏一度变成 `Pro/MiniMaxAI/MiniMax-M2.7`
- **排查**：读 `~/.claude/settings.json`，发现 `env` 里被写入了 `ANTHROPIC_BASE_URL=http://127.0.0.1:15721`（本地代理）或 SiliconFlow 地址 + 一堆 `ANTHROPIC_DEFAULT_*_MODEL` 映射；`Test-NetConnection 127.0.0.1 15721` 返回 True，占用进程是 `cc-switch`
- **原因**：**`settings.json` 的 `env` 优先级高于窗口环境变量**，CC Switch 退出时把“当前启用的供应商”写回文件，压掉了 `setx` 的配置
- **处理**：备份 `settings.json.bak-20261219` → 清掉其中所有 `ANTHROPIC_*` 项 → 不再启动 CC Switch
- **教训**：多层配置要分清谁赢；第三方切换工具会改文件，和环境变量同时用必然打架，只能二选一

### 失败 3：`ECONNREFUSED`
- **现象**：`Connection refused - a firewall or proxy may be blocking it (ECONNREFUSED) · Retrying ...`
- **排查**：`settings.json` 里残留 `HTTPS_PROXY=http://127.0.0.1:7897`；`Test-NetConnection 127.0.0.1 7897` 返回 False，系统代理 `ProxyEnable=0`
- **原因**：代理指向一个没运行的 Clash 端口，所有请求打到空端口
- **处理**：移除代理变量（备份 `settings.json.bak-proxy-20261219`），改为直连
- **验证**：PowerShell 直接 POST `https://api.deepseek.com/anthropic/v1/messages`，返回 `HTTP 200 · model = deepseek-flash`
- **教训**：`ECONNREFUSED` 一定是“端口没人听”，先查本地端口和代理，不要怀疑模型

---

## 三、Key 安全自查

| 检查位置 | 结果 | 处理 |
|---|---|---|
| `~/.claude/settings.json` | 曾明文写入 SiliconFlow Key | 已清理 `ANTHROPIC_*` 字段 |
| 对话截图 | 有 2 张截图出现明文 `sk-` 前缀 Key | ⚠️ 需去 DeepSeek 后台重置该 Key |
| Git 暂存区 / 仓库 | `.gitignore` 已含 `.env`、`node_modules/`；`AGENTS.md` 无密钥 | ✅ 通过 |
| `opencode.json` | 未使用该工具 | 不涉及 |

**已泄露 Key 的处置顺序（本课要求）**：① 先废 Key（后台删除/重置）→ ② 断根（查对话、截图、Git 历史）→ ③ 查账（核对用量有无异常）。

---

## 四、记录卡末尾三问

**1. 哪一步最容易失败？**
步骤 3「接模型」。今天三次失败全在这一步，且都不是“命令写错”，而是**配置冲突**（旧模型名、被第三方工具覆盖、代理指向空端口）。相比之下安装和启动一次就过。

**2. 哪一步涉及 Key？怎么防泄露？**
只涉及步骤 3。三条防线：Key 只写进本机环境变量或配置文件、永不贴进对话和群、截图前先打码。另外把 `.env` 一类文件写进 `.gitignore`，提交前用 `git diff` 扫一眼。

**3. 换台电脑重跑，会卡在哪？**
会卡在步骤 3 和步骤 4：
- 环境变量不随项目走，新电脑要重新 `setx` 三条，且模型名要先查官方文档确认；
- 新电脑若装了 CC Switch 之类的切换工具，会把 `settings.json` 改回去，需要先确认不冲突；
- `AGENTS.md` 随仓库走不会丢，但如果是用 `/init` 自动生成的，换电脑后建议重新生成一次并与手写版合并。

---

## 五、下一步（补齐步骤 5–9）

```powershell
cd "C:\Users\LHL\Desktop\vibe-week1"
claude
```

1. Shift+Tab 切到 **Plan 模式**，输入：
   `请阅读 @index.html，解释页面分区结构，5 句话以内，不要修改任何文件`
2. 切回默认模式，输入：
   `请在 index.html 页脚加一行「© 2026 李宏乐」，只改这一个文件，改完展示 diff`
3. 终端执行 `git status --short`、`git diff`，浏览器 F5 看页脚 → 截图
4. 输入 `/undo`，再 `git status --short` 确认回到改动前 → 截图
5. 重发第 2 步提示词，确认成功后再 `git commit -m "feat: 添加页脚版权信息"`

每完成一步，把“实际证据”那一栏补上截图文件名。
