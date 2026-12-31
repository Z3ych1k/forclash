"""Check representative first matches without requiring a subscription."""
from pathlib import Path
import re

root = Path(__file__).parent
ini = (root.parent / 'OpenClash.ini').read_text(encoding='utf8')
rows = (root / 'ChinaApps.list').read_text(encoding='utf8').splitlines()
rows = [r for r in rows if not r.startswith('#')]
assert len(rows) == len(set(rows)) and len(rows) > 1000
assert all(re.fullmatch(r'DOMAIN(?:-SUFFIX)?,[a-z0-9.-]+', r) for r in rows)
rules = []
for line in ini.splitlines():
    if not line.startswith('ruleset='):
        continue
    group, item = line[8:].split(',', 1)
    if item.endswith('/ChinaApps.list'):
        rules.extend((group, *r.split(',')) for r in rows)
    elif item.startswith('[]DOMAIN,') or item.startswith('[]DOMAIN-SUFFIX,'):
        rules.append((group, *item[2:].split(',')))

def match(host):
    return next((g for g, k, d in rules if host == d or
                 (k == 'DOMAIN-SUFFIX' and host.endswith('.'+d))), None)

hosts = """ximalaya.com audio.xmcdn.com lrts.me music.163.com music.126.net
y.qq.com kugou.com kuwo.cn qishui.com qingting.fm lizhi.fm xiaoyuzhoufm.com
fanqienovel.com novelfm.com qimao.com qidian.com hongguoduanju.com
channels.weixin.qq.com finder.video.qq.com wx.qpic.cn douyinvod.com
kuaishou.com youku.com alicdn.com heytap.com coloros.com oppo.com vivo.com
iqoo.com jd.com meituan.com""".split()
for host in hosts:
    assert match(host) == '🇨🇳 国内', host
for host in 'hatch.metaaivm.com hatch-api.meta.ai api.meta.ai'.split():
    assert match(host) == '🦋 Muse', host
assert match('other.metaaivm.com') != '🦋 Muse'
for host in 'muse.ai chatgpt.com tiktok.com bilibili.com apple.com microsoft.com'.split():
    assert match(host) not in (None, '🇨🇳 国内'), host
for host in 'larksuite.com aliexpress.com webnovel.com'.split():
    assert match(host) != '🇨🇳 国内', host
print(len(rows), 'rules;', len(hosts), 'domestic samples passed')
