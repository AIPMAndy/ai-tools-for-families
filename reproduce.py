"""Score two rounds of manual checks. Use yes/no/missing in Chinese."""
from collections import defaultdict
from pathlib import Path
import csv, sys

path = Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).with_name('samples.csv')
pairs = defaultdict(dict)
with path.open(encoding='utf-8-sig') as f:
    for r in csv.DictReader(f):
        tool, n = r['tool'],r['round']
        vals = tuple(r['q'+str(i)] for i in range(1,7))
        if not tool or n not in ('1','2') or n in pairs[tool] or set(vals)-{'是','否','缺'}:
            raise ValueError('检查工具代号、轮次或标签。')
        pairs[tool][n] = vals
if not pairs:
    raise ValueError('没有样例。')
for tool, rounds in pairs.items():
    if set(rounds) != {'1','2'}:
        raise ValueError('每种工具需两轮。未测项写缺。')
    a, b = rounds['1'], rounds['2']
    both = [i+1 for i,p in enumerate(zip(a,b)) if '缺' not in p]
    stable = [i for i in both if a[i-1] == b[i-1] == '是']
    def rate(x,y):
        return f'{x}/{y}' if y else '无法判断'
    print(tool, '已测通过',rate((a+b).count('是'),12-(a+b).count('缺')),
          '连续通过',rate(len(stable),len(both)),stable,'两轮齐全',both)
    for i,p in enumerate(zip(a,b),1):
        print(i, *p)
