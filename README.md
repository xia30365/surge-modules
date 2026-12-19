# Surge 远程模块镜像

从 iPhone 16 的 Surge 中整理出的 3 个远程安装模块（`type: installed`），镜像到本仓库，便于统一更新和备份。

## 包含的模块

| 模块 | 本仓库文件 | 上游来源 | 说明 |
|---|---|---|---|
| Siri 大模型 | [modules/Siri-LLM.sgmodule](modules/Siri-LLM.sgmodule) | [githubdulong/Script](https://github.com/githubdulong/Script/tree/master/BabyBackup/siri-llm) | 已把 5 个远程脚本和图标改指向本仓库 |
| Skip Proxy And Real-IP Lists | [modules/Skip-Proxy-And-Real-IP-Lists.sgmodule](modules/Skip-Proxy-And-Real-IP-Lists.sgmodule) | [czy13724/Surge](https://github.com/czy13724/Surge) | 纯规则，原样镜像 |
| Hide VPN Icon | [modules/Hide-VPN-Icon.sgmodule](modules/Hide-VPN-Icon.sgmodule) | [Rabbit-Spec/Surge](https://github.com/Rabbit-Spec/Surge) | 纯配置，原样镜像 |

Siri 大模型的 5 个脚本在 [scripts/siri-llm](scripts/siri-llm)，图标在 [icons/siri-llm.png](icons/siri-llm.png)，上游 MIT 许可与 NOTICE 保存在 [licenses/siri-llm](licenses/siri-llm)。

## 自动更新

- 本地/CI 运行 `python3 scripts/sync_upstream.py`，会从上游拉取最新模块、脚本和图标；有变化才写入文件。
- GitHub Actions 每天北京时间 09:30 自动执行（也可手动触发），上游有更新时自动提交。
- Siri 大模型的模块文件会在拉取时自动把上游脚本地址改回本仓库地址，所以更新上游后 iPhone 仍从本仓库加载脚本。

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
