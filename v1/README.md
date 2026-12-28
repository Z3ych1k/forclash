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

## 国内应用合集

[ChinaApps.list](rules/ChinaApps.list) 使用 Subconverter 的 DOMAIN 和 DOMAIN-SUFFIX 格式，归入 🇨🇳 国内，默认 DIRECT。顺序为自定义规则、局域网和专用分组、国内基础域名与应用合集、ACL4SSR、GEOIP CN、未匹配。上方专用分组仍优先。

- 音乐和听书覆盖 QQ 音乐、网易云音乐、酷狗、酷我、汽水、喜马拉雅、懒人听书、蜻蜓 FM、荔枝和小宇宙等。
- 网文和视频覆盖番茄、七猫、阅文、书旗、红果、抖音、快手、优酷及微信相关域名。视频号常用的 channels.weixin.qq.com、finder.video.qq.com 和 qpic.cn 已由 qq.com 和 cn 后缀覆盖。
- 手机与生活服务覆盖 OPPO、HeyTap、vivo、iQOO、小米、华为、荣耀、阿里、京东、美团和拼多多等。共用 CDN 可能承载不同业务，遇到例外可在顶部自定义区按完整域名指定出口。

更新订阅后，在生成的 YAML 中搜索 xmcdn.com、novelfm.com、heytap.com 和 vivo.com，确认目标为 🇨🇳 国内。如果都没有，请检查转换后端拉取列表的日志和缓存。域名列表不会更改 AdGuard Home 或 OpenClash DNS 上游。

### 维护来源

应用规则从 [V2Fly domain-list-community](https://github.com/v2fly/domain-list-community/tree/5343d81a067f804973486eb9986977b298959363/data) 的国内应用分类与厂商文件递归提取，保留 [MIT 授权](rules/LICENSE-v2fly)。在本仓库根目录执行 `python3 v1/rules/build.py /path/to/domain-list-community` 可重建。检查差异后再发布。跳过部分国际业务、广告追踪标记和大型云平台分类，过滤只作用于新增列表。手工补充的五个域名参考 [ChinaMax](https://github.com/blackmatrix7/ios_rule_script/tree/master/rule/Clash/ChinaMax)，直接写在模板中。
