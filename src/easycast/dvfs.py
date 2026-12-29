import os,sys,time,json
from pathlib import Path
base=Path('/userdata/system/easycast')
session=Path('/boot/PPSSPP_VULKAN/transaction/session/state.json')
gpu=Path('/sys/class/devfreq/1800000.gpu')
minimum=gpu/'min_freq'
def note(msg):
    with (base/'exit.log').open('a') as f:
        print(time.strftime('%F %T'),msg,file=f,flush=True)
        os.fsync(f.fileno())
def state():
    return json.loads(session.read_text())

gov=gpu/'governor'
cap=gpu/'max_freq'
pid=int(sys.argv[1])
old=gov.read_text().strip()
limit=cap.read_text().strip()
if old!='simple_ondemand' or int(limit)!=max(map(int,(gpu/'available_frequencies').read_text().split())) or int(minimum.read_text())!=min(map(int,(gpu/'available_frequencies').read_text().split())):
    note('custom GPU policy: keep current limits')
    Path(sys.argv[2]+'.off').touch()
    sys.exit(0)
boot=state()['boot_id']
try:
    gov.write_text('performance')
    assert gov.read_text().strip()=='performance'
    note('DVFS ready '+old+' '+limit)
    Path(sys.argv[2]).touch()
    while Path('/proc/%d'%pid).exists():time.sleep(.25)
    for _ in range(150):
        try:
            m=state()
            if m['boot_id']!=boot:break
            if m['phase']=='menu' and Path('/proc/%d'%m['pid']).exists() and 'Mali-G57' in (Path(m['folder'])/'menu.log').read_text(errors='ignore'):
                time.sleep(2)
                break
        except (KeyError,OSError,ValueError):pass
        time.sleep(.2)
    else:note('menu timeout: fallback')
finally:
    try:
        if cap.read_text().strip()!=limit:cap.write_text(limit)
    finally:
        gov.write_text(old)
    note('DVFS restored '+gov.read_text().strip()+' '+cap.read_text().strip())
