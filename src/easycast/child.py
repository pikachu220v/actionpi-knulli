import os,sys,subprocess,signal,time,select
from pathlib import Path
from evdev import InputDevice,ecodes
sys.path.insert(0,"/boot/ACTIONPI_FIXES")
from home_exit import register
root=Path('/userdata/system/easycast')
def log(msg):
    with (root/'exit.log').open('a') as f:
        print(time.strftime('%F %T'),msg,file=f,flush=True)
        os.fsync(f.fileno())
pad=next((p for p in (InputDevice(str(x)) for x in Path('/dev/input').glob('event*')) if p.name=='adc_gamepad'),None)
log('watch '+str(pad.path if pad else 'no pad'))
proc=subprocess.Popen(['flycast',*sys.argv[1:]],executable=str(root/'easycast'))
register(proc.pid,'/usr/bin/flycast')
keys=set()
while proc.poll() is None:
    if pad is None:
        proc.wait()
        break
    if not select.select([pad.fd],[],[],.2)[0]:
        continue
    for e in pad.read():
        if e.type!=ecodes.EV_KEY:continue
        if e.value:keys.add(e.code)
        else:keys.discard(e.code)
        if {314,315} <= keys:
            log('SELECT+START SIGINT')
            proc.send_signal(signal.SIGINT)
            proc.wait()
            break
log('returned '+str(proc.returncode))
sys.exit(proc.returncode if proc.returncode>=0 else 128-proc.returncode)
