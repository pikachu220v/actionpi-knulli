"""Patch only the checked EasyCast payload into both clean v1.0.9 images."""
from pathlib import Path
import sys,copy,hashlib,importlib.util,io,json,os,re,subprocess,tarfile
ROOT=Path(__file__).resolve().parents[1];OUT=Path(os.environ.get('ACTIONPI_IMAGE_DIR',ROOT/'outputs'));PREP=OUT/'public-v1.0.10-prep'
PAYLOAD=Path(os.environ.get('ACTIONPI_FLYCAST_STANDALONE_PAYLOAD',ROOT/'outputs/public-v1.0.10-prep/payload'))
HELPER=Path(os.environ.get('ACTIONPI_FAT_HELPER',ROOT/'outputs/github-public/actionpi-knulli/tools/fat32_image.py'))
spec=importlib.util.spec_from_file_location('fat106',HELPER);fatmod=importlib.util.module_from_spec(spec);spec.loader.exec_module(fatmod)
sha=lambda d:hashlib.sha256(d).hexdigest()
def linux(p):
 s=p.resolve().as_posix();return '/mnt/'+s[0].lower()+s[2:] if len(s)>1 and s[1]==':' else s
def wsl(*a):subprocess.run((['wsl','-d','Ubuntu','--',*a] if os.name=='nt' else list(a)),check=True)
def ranges(fat,paths):
 result=[(fat.offset,fat.data_offset)];names={'/'}
 for path in paths:
  parts=path.strip('/').split('/')
  for i in range(1,len(parts)+1):names.add('/'+'/'.join(parts[:i]))
 for n in sorted(names):
  try:c=fat.root if n=='/' else fat.locate(n)[2]
  except FileNotFoundError:continue
  if c:result.extend((fat.cluster_offset(x),fat.cluster_offset(x)+fat.cluster_size) for x in fat.chain(c))
 return result
def build(crc=False):
 edition='crc-ko' if crc else 'standard';suffix='-crc-ko' if crc else '';source=OUT/('action-pi-knulli-v1.0.9'+suffix+'.img');final=OUT/('action-pi-knulli-v1.0.10'+suffix+'.img');partial=final.with_suffix('.img.partial');stage=PREP/edition;stage.mkdir(parents=True,exist_ok=True)
 assert not final.exists() and not partial.exists(),'Refuse overwrite'
 expected=json.loads(source.with_suffix('.manifest.json').read_bytes())['sha256']
 protected={p.name:(p.stat().st_size,p.stat().st_mtime_ns) for p in OUT.glob('action-pi-knulli-v1.0.9*.img*')}
 S=ROOT/'outputs/github-public/actionpi-knulli/src/easycast'
 additions={'system/easycast/easycast':(ROOT/'outputs/easycast-port-review/trial/easycast-exit5').read_bytes()}
 for f in ['run-easycast.sh','dvfs.py','child.py','SDL_adc_gamepad.cfg','SDL_Keyboard.cfg']:
  key='system/easycast/'+('profile/config/flycast/mappings/' if f.endswith('.cfg') else '')+f
  additions[key]=(S/f).read_bytes()
 changed={}
 with source.open('rb') as f:
  fat=fatmod.Fat32Editor(f,fatmod.BOOT_RESOURCE_OFFSET);original=fat.read_file('/STABLE_V119/settings.tar.gz');payload=json.loads(fat.read_file('/STABLE_V119/payload.json'));assert sha(original)==payload['payloads']['settings.tar.gz']
  old_clusters=list(fat.chain(fat.locate('/STABLE_V119/settings.tar.gz')[2]));records={}
  replacements={}
  for folder in ('ACTIONPI_FIXES','MALI_MENU_TRIAL'):
   names=['retroarch_rotation_launcher.py']
   if folder=='ACTIONPI_FIXES':names.append('actionpi_ui_fixes.py')
   for file in names:
    name=folder+'/'+file
    prev=fat.read_file('/'+name)
    assert prev==(ROOT/'outputs/public-v1.0.10-prep/private'/file).read_bytes() if file.startswith('actionpi_ui') else prev==(ROOT/'outputs/public-v1.0.9-prep/standard/ACTIONPI_FIXES'/file).read_bytes()
    changed[name]=(S/file).read_bytes()
    replacements[sha(prev)]=sha(changed[name])
  for folder in ('ACTIONPI_FIXES','MALI_MENU_TRIAL'):
   name=folder+'/manifest.json'
   try: raw=fat.read_file('/'+name)
   except FileNotFoundError:continue
   updated=raw
   for a,b in replacements.items():updated=updated.replace(a.encode(),b.encode())
   if updated!=raw:json.loads(updated);changed[name]=updated
  with tarfile.open(fileobj=io.BytesIO(original),mode='r:gz') as src:
   members=src.getmembers();old={e.name:src.extractfile(e).read() for e in members if e.isfile()};conf=old['system/knulli.conf'].decode()
   assert 'system.language=en_US' in conf.splitlines() and 'wifi.enabled=0' in conf.splitlines()
   assert not any(re.match(r'^wifi(?:\.\d+)?\.(?:ssid|key)=.+',s) for s in conf.splitlines())
   target=io.BytesIO()
   with tarfile.open(fileobj=target,mode='w:gz',compresslevel=6,format=tarfile.PAX_FORMAT) as dst:
    done=set()
    for e in members:
     if e.name in additions:
      d=additions[e.name];n=copy.copy(e);n.size=len(d);dst.addfile(n,io.BytesIO(d));done.add(e.name)
     else:
      d=old.get(e.name);dst.addfile(copy.copy(e),io.BytesIO(d) if d is not None else None);records[e.name]=(e.mode,e.type,e.linkname,sha(d) if d is not None else None)
    for n,d in additions.items():
     if n in done:continue
     e=tarfile.TarInfo(n);e.size=len(d);e.mode=0o755 if n.endswith(('.py','.so','.so.1','/bin/flycast','/easycast','/run-easycast.sh')) else 0o644;e.uname=e.gname='root';dst.addfile(e,io.BytesIO(d))
   settings=target.getvalue()
  with tarfile.open(fileobj=io.BytesIO(settings),mode='r:gz') as t:
   actual={e.name:e for e in t}
   for n,record in records.items():
    e=actual[n];d=t.extractfile(e).read() if e.isfile() else None;assert record==(e.mode,e.type,e.linkname,sha(d) if d is not None else None),n
   for n,d in additions.items():assert t.extractfile(n).read()==d,n
   assert not any('flycast-vulkan-trial' in n or 'flycast-vulkan/backups' in n for n in actual)
   for n in ('system/flycast-vulkan/rotation/libvulkan.so','system/flycast-vulkan/rotation/libvulkan.so.1'):assert sha(t.extractfile(n).read())=='9ff405b7d5be3a9b23bb933aacd35a6e9250bc8723f30e79fad42b9ac769d383'
   assert 'system.telemetry=0' in conf.splitlines()
   if crc:
    for n,m in payload['personal_arcade_cores']['cores'].items():assert sha(t.extractfile('system/custom-cores/'+n).read())==m['sha256']
    payload['personal_arcade_cores']['variant']='v1.0.10-crc-ko'
  payload['public_version']='v1.0.10';payload.pop('image_revision',None);payload['payloads']['settings.tar.gz']=sha(settings)
  payload['runtime_updates'].update(easycast=True,easycast_gpu_dvfs=True,flycast_standalone_vulkan=True,flycast_standalone_version='2.7',flycast_standalone_menu='L3',flycast_standalone_settings_persistent=True,boot_diagnostic_snapshot_disabled=True)
  changed['STABLE_V119/settings.tar.gz']=settings;changed['STABLE_V119/payload.json']=(json.dumps(payload,ensure_ascii=False,indent=2)+'\n').encode()
  allowed=ranges(fat,list(changed));stable={p:sha(fat.read_file(p)) for p in ['/partitions/BOOT.IMG','/partitions/ENV.IMG','/STABLE_V119/firstboot.py','/MALI_MENU_TRIAL/mali_session.py','/PPSSPP_VULKAN/mali_autostart.py','/boot-custom.sh','/ACTIONPI_ZRAM/service.py','/ACTIONPI_FIXES/saturn/yabasanshiro','/ACTIONPI_FIXES/saturn/run.py','/ACTIONPI_FIXES/actionpi_app_launcher.py','/ACTIONPI_FIXES/flycast_gl_rotation.so']}
 for n,d in changed.items():p=stage/n;p.parent.mkdir(parents=True,exist_ok=True);p.write_bytes(d)
 print('COPY_SOURCE',edition,flush=True);h=hashlib.sha256()
 with source.open('rb') as a,partial.open('xb') as b:
  while d:=a.read(16*1024*1024):h.update(d);b.write(d)
  b.flush();os.fsync(b.fileno())
 assert h.hexdigest()==expected,'Source identity mismatch'
 arg=linux(partial)+'@@'+str(fatmod.BOOT_RESOURCE_OFFSET)
 for n in changed:wsl('mcopy','-o','-i',arg,linux(stage/n),'::/'+n)
 with partial.open('r+b') as f:
  fat=fatmod.Fat32Editor(f,fatmod.BOOT_RESOURCE_OFFSET)
  for c in old_clusters:
   if fat.next_cluster(c)==0:f.seek(fat.cluster_offset(c));f.write(bytes(fat.cluster_size))
  for n,d in changed.items():assert fat.read_file('/'+n)==d,n
  assert stable=={p:sha(fat.read_file(p)) for p in stable};allowed+=ranges(fat,list(changed))
 merged=[]
 for a,b in sorted(allowed):
  if merged and a<=merged[-1][1]:merged[-1][1]=max(b,merged[-1][1])
  else:merged.append([a,b])
 print('VERIFY_IMAGE_AND_HASH',edition,flush=True);h=hashlib.sha256();cursor=compared=0
 with source.open('rb') as a,partial.open('rb') as b:
  for start,end in merged+[[source.stat().st_size,source.stat().st_size]]:
   while cursor<start:
    n=min(16*1024*1024,start-cursor);d=b.read(n);assert len(d)==n and a.read(n)==d,'Unexpected change '+str(cursor);h.update(d);cursor+=n;compared+=n
   a.seek(end)
   while cursor<end:
    n=min(16*1024*1024,end-cursor);d=b.read(n);assert len(d)==n;h.update(d);cursor+=n
 assert protected=={p.name:(p.stat().st_size,p.stat().st_mtime_ns) for p in OUT.glob('action-pi-knulli-v1.0.9*.img*')}
 partial.rename(final)
 report={'version':'v1.0.10','edition':edition,'image':final.name,'bytes':final.stat().st_size,'sha256':h.hexdigest(),'source_image':source.name,'source_sha256':expected,'changed_files':{p:sha(d) for p,d in changed.items()},'added_or_updated_userdata':{p:sha(d) for p,d in additions.items()},'defaults':payload['defaults'],'checks':{'unchanged_tar_members_preserved':True,'crc_arcade_cores_preserved':crc,'kernel_mali_wifi_ppsspp_zram_unchanged':True,'private_configuration_copied':False,'unchanged_bytes_compared':compared,'old_images_unchanged':True,'boot_and_userdata_payload_readback':True},'hardware_validation':'EasyCast user trial: 1.5x, SELECT+START, ES return and delayed GPU restoration. Clean image boot and fresh profile not separately tested.'}
 report.pop('image_revision',None)
 final.with_suffix('.manifest.json').write_text(json.dumps(report,ensure_ascii=False,indent=2)+'\n',encoding='utf8');final.with_suffix('.sha256').write_text(report['sha256']+'  '+final.name+'\n');(stage/'IMAGE_BUILD_RESULT.json').write_text(json.dumps(report,ensure_ascii=False,indent=2)+'\n',encoding='utf8');print('BUILT',final.name,report['sha256'],flush=True)
if __name__=='__main__':build(sys.argv[1]=='crc-ko')
