"""Build ChinaApps.list from a local v2fly/domain-list-community checkout."""
import re
import sys
from pathlib import Path

data = Path(sys.argv[1]) / 'data'
groups = [
    ('音乐、播客与听书', 'tencent-tme netease qingtingfm lizhi xiaoyuzhou dedao'),
    ('网文与短剧', 'fqnovel qimao yuewen shuqi ciweimao'),
    ('字节与短视频', 'bytedance kuaishou'),
    ('腾讯与微信', 'tencent'),
    ('阿里与优酷', 'alibaba'),
    ('手机与智能设备', 'oppo vivo xiaomi huawei honor meizu'),
    ('影音娱乐与社交', 'category-entertainment-cn category-social-media-cn'),
    ('购物与生活', 'jd meituan pinduoduo ctrip dewu suning dangdang smzdm'),
]
skip = set('lark-global tiktok bytedance-ai-!cn webnovel bilibili category-games-cn tencent-games tencent-dev qcloud aliyun alibabacloud volcengine aligames trae'.split())
visited = set()
seen = set()
out = ['# Source: v2fly/domain-list-community (MIT), see LICENSE-v2fly']

def collect(name):
    if name in visited or name in skip:
        return
    visited.add(name)
    for line in (data / name).read_text(encoding='utf8').splitlines():
        parts = line.partition('#')[0].split()
        if not parts or set(parts[1:]) & {'@!cn', '@ads', '@telemetry'}:
            continue
        item = parts[0]
        if item.startswith('include:'):
            collect(item[8:])
            continue
        kind, _, host = item.rpartition(':')
        host = host.lower()
        if kind not in ('', 'domain', 'full') or not re.fullmatch(r'[a-z0-9-]+(?:\.[a-z0-9-]+)+', host):
            continue
        if host.endswith('.cn') or host in ('qq.com','163.com','mi.com','weixin.com','douyin.com','jd.com','taobao.com','alipay.com'):
            continue
        if any(token in host for token in ('aliexpress', 'lazada', 'global', 'intl', 'international', 'larksuite', 'tiktok', 'capcut')):
            continue
        rule = ('DOMAIN,' if kind == 'full' else 'DOMAIN-SUFFIX,') + host
        if rule not in seen:
            seen.add(rule)
            out.append(rule)

for label, names in groups:
    out.append('# ' + label)
    for name in names.split():
        collect(name)
Path(__file__).with_name('ChinaApps.list').write_text('\n'.join(out) + '\n', encoding='utf8')
