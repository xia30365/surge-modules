# Surge 远程模块镜像

从 iPhone 16 的 Surge 中整理出的 3 个远程安装模块（`type: installed`），镜像到本仓库，便于统一更新和备份。

## 包含的模块

| 模块 | 本仓库文件 | 上游来源 | 说明 |
|---|---|---|---|
| Siri 大模型 | [modules/Siri-LLM.sgmodule](modules/Siri-LLM.sgmodule) | [githubdulong/Script](https://github.com/githubdulong/Script/tree/master/BabyBackup/siri-llm) | 已把 5 个远程脚本和图标改指向本仓库 |
| Skip Proxy And Real-IP Lists | [modules/Skip-Proxy-And-Real-IP-Lists.sgmodule](modules/Skip-Proxy-And-Real-IP-Lists.sgmodule) | [czy13724/Surge](https://github.com/czy13724/Surge) | 纯规则，原样镜像 |
| Hide VPN Icon | [modules/Hide-VPN-Icon.sgmodule](modules/Hide-VPN-Icon.sgmodule) | [Rabbit-Spec/Surge](https://github.com/Rabbit-Spec/Surge) | 纯配置，原样镜像 |

Siri 大模型的 5 个脚本在 [scripts/siri-llm](scripts/siri-llm)，图标在 [icons/siri-llm.png](icons/siri-llm.png)，上游 MIT 许可与 NOTICE 保存在 [licenses/siri-llm](licenses/siri-llm)。

## iPhone 16 当前状态

- `Siri 大模型（GitHub）`：已启用，本地模块由 iCloud 同步到 iPhone，5 个脚本从本仓库拉取；原来的远程模块 `Siri 大模型` 已停用。
- `Skip Proxy And Real-IP Lists`：继续使用原远程模块；内容和上游最新版一致，本仓库保留了镜像。
- `Hide VPN Icon`：继续使用原远程模块（未启用）；内容和上游最新版一致，本仓库保留了镜像。

## 更新方式

- 本地运行 `python3 scripts/sync_upstream.py`，会从上游拉取最新模块、脚本和图标；有变化才写入文件，然后提交并推送即可。
- Siri 大模型的模块文件会在拉取时自动把上游脚本地址改回本仓库地址，所以更新上游后 iPhone 仍从本仓库加载脚本。
- iPhone 上的 `Siri 大模型（GitHub）` 模块文本来自本仓库的 `modules/Siri-LLM.sgmodule`（模块名改为 `Siri 大模型（GitHub）`）。若上游模块头部或脚本清单变化，需要把新文件重新同步到 iCloud 的 `Surge Documents` 并替换该文件；仅脚本逻辑更新时，Surge 会直接从本仓库拉新脚本。

## 在 iPhone 16 上安装

在 iPhone 16 上用 Safari 打开对应的 `surge:///install-module?url=...` 链接，会交给 Surge 安装/更新；也可以把下面的 raw 地址粘贴到 Surge 的模块安装入口。

- Siri 大模型：
  - 安装链接：`surge:///install-module?url=https%3A%2F%2Fraw.githubusercontent.com%2Fxia30365%2Fsurge-modules%2Fmain%2Fmodules%2FSiri-LLM.sgmodule`
  - Raw：`https://raw.githubusercontent.com/xia30365/surge-modules/main/modules/Siri-LLM.sgmodule`
- Skip Proxy And Real-IP Lists：
  - 安装链接：`surge:///install-module?url=https%3A%2F%2Fraw.githubusercontent.com%2Fxia30365%2Fsurge-modules%2Fmain%2Fmodules%2FSkip-Proxy-And-Real-IP-Lists.sgmodule`
  - Raw：`https://raw.githubusercontent.com/xia30365/surge-modules/main/modules/Skip-Proxy-And-Real-IP-Lists.sgmodule`
- Hide VPN Icon：
  - 安装链接：`surge:///install-module?url=https%3A%2F%2Fraw.githubusercontent.com%2Fxia30365%2Fsurge-modules%2Fmain%2Fmodules%2FHide-VPN-Icon.sgmodule`
  - Raw：`https://raw.githubusercontent.com/xia30365/surge-modules/main/modules/Hide-VPN-Icon.sgmodule`

> 仓库设为公开，方便 Surge 直接匿名拉取 raw 文件；内容均为开源模块和脚本，不包含密钥。Siri 大模型安装后，原有模块参数（服务商、密钥、模型名）需要在模块设置里核对或重新填写。
