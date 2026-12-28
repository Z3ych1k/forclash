# OpenClash 分流模板 v1

适用于本地 Subconverter 转 Clash 配置。仅定义分流和策略组，DNS 由路由器管理。原 config1.ini 独立保留。

## 切换

1. 备份原订阅设置和可用配置，复制一份订阅使用不同文件名。保留原订阅地址与转换后端，只替换自定义模板 URL。
2. 使用 https://raw.githubusercontent.com/Z3ych1k/forclash/main/v1/OpenClash.ini 。更新副本，检查转换日志。确认生成的规则含 muse.ai、国内列表、末尾 MATCH 指向未匹配后，再启用副本。
3. 在所有-手动中选一个可用节点，国外默认引用它。Muse、ChatGPT、Gemini 等可分别指定出口。地区自动组依赖节点名称，空组请改选手动。检查历史保存的策略选择。Apple、Microsoft、BiliBili 和国内默认直连。🐟 未匹配默认跟随 🌍 国外，也可单独选 DIRECT。图标是组名的一部分，复制组名时请保留图标及空格。升级后请重新核对各组选择。检测站没有特殊豁免。
4. 重新打开应用，在连接页核对域名、规则、策略链和最终节点。若转换失败或异常，切回原配置。不要把真实订阅提交到公共转换站。

## 自己添加域名

打开 [编辑模板](https://github.com/Z3ych1k/forclash/edit/main/v1/OpenClash.ini)，在文件开头自定义区加一行，保存 Commit changes，再更新订阅。缓存未过期时可能要稍后重试。

```ini
ruleset=DIRECT,[]DOMAIN,files.example.org
ruleset=🌍 国外,[]DOMAIN-SUFFIX,example.org
ruleset=🦋 Muse,[]DOMAIN,agent.example.net
```

从上到下首次命中。第一行只让 files.example.org 直连，第二行让 example.org 和其他子域走国外，第三行指定 Muse。不要带协议、路径、端口或星号。行首分号表示禁用。组名须完全一致。仓库公开，私人域名、内网例外、密钥和订阅地址请留在本地。

## 范围

常用域名精选，非完整服务清单。共享域名按服务商归组，不保证所有客户端请求同出口。国内补充列表来自 [ACL4SSR](https://github.com/ACL4SSR/ACL4SSR/blob/master/Clash/ChinaDomain.list)，会随上游更新。CN IP 匹配使用本地 GeoIP 数据且不主动触发解析。私有地址直连不授予网络权限。未收录的国内域名可能走代理，按连接记录补充。配置不能保证 DNS 或 IPv6 接管。
