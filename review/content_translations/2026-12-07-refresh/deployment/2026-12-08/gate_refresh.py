"""One controlled gate-only refresh of an existing, still-empty review cycle."""
import argparse,collections,datetime,hashlib,json,os,sqlite3
from pathlib import Path

def digest(value):
 return hashlib.sha256(json.dumps(value,sort_keys=True,ensure_ascii=False,default=str).encode()).hexdigest()
def snapshot(db):
 tables=[r[0] for r in db.execute("SELECT name FROM sqlite_master WHERE type='table' AND name NOT LIKE 'sqlite_%' ORDER BY name")]
 return {name:[dict(row) for row in db.execute('SELECT * FROM "'+name+'" ORDER BY rowid')] for name in tables}
def refresh(path,manifest_path,manifest_sha,apply=False,expected=None,backup_dir=None):
 raw=Path(manifest_path).read_bytes();assert hashlib.sha256(raw).hexdigest()==manifest_sha,'Stale manifest';m=json.loads(raw);assert m['language'] in ('fr','it') and m['schema_version']==1
 sections={x['id']:x for x in m['sections']};assert len(sections)==len(m['sections'])
 for x in sections.values():assert x['status']==('Freigegeben' if x['german_stage'] in {'1F','2W','2A','2F'} else 'Gesperrt')
 db=sqlite3.connect(str(path) if apply else Path(path).resolve().as_uri()+'?mode=ro',uri=not apply,timeout=15);db.row_factory=sqlite3.Row
 try:
  db.execute('BEGIN IMMEDIATE' if apply else 'BEGIN');before=snapshot(db);token=digest(before);assert expected is None or token==expected,'Concurrent database change'
  rows={r['id']:r for r in before['review_items']};assert set(rows)==set(sections),'Section membership changed'
  assert all(not (r.get('stage') or '').strip() and not r.get('assignee') for r in rows.values()),'New reviewer activity; refuse refresh'
  assert all(str(r['group_id'])==str(sections[k]['group_id']) and r['order_num']==sections[k]['order_num'] for k,r in rows.items()),'Section order changed'
  changes=[{'id':k,'before':rows[k]['status'],'after':x['status']} for k,x in sections.items() if rows[k]['status']!=x['status']]
  backup_sha=None
  if apply:
   assert expected and backup_dir,'Apply requires dry-run snapshot and private backup directory';folder=Path(backup_dir);folder.mkdir(parents=True,exist_ok=True,mode=0o700);os.chmod(folder,0o700)
   backup=folder/(m['language']+'-'+datetime.datetime.now(datetime.timezone.utc).strftime('%Y%m%dT%H%M%S%fZ')+'.sqlite');assert not backup.exists()
   with sqlite3.connect(Path(path).resolve().as_uri()+'?mode=ro',uri=True) as source,sqlite3.connect(backup) as saved:
    source.backup(saved);assert saved.execute('PRAGMA integrity_check').fetchone()[0]=='ok'
   os.chmod(backup,0o600);backup_sha=hashlib.sha256(backup.read_bytes()).hexdigest()
   for c in changes:
    db.execute('UPDATE review_items SET status=? WHERE id=? AND status=?',(c['after'],c['id'],c['before']));assert db.execute('SELECT changes()').fetchone()[0]==1
    r=rows[c['id']]
    db.execute('INSERT INTO audit_log (item_id,changed_by,old_stage,new_stage,old_status,new_status,old_assignee,new_assignee,timestamp) VALUES (?,?,?,?,?,?,?,?,?)',(c['id'],'system:canonical-gate-refresh',r['stage'],r['stage'],c['before'],c['after'],r['assignee'],r['assignee'],datetime.datetime.now(datetime.timezone.utc).replace(tzinfo=None).isoformat(' ')))
   after=snapshot(db)
   for name,content in before.items():
    if name=='review_items':
     expected_rows=[dict(r,status=sections[r['id']]['status']) for r in content];assert after[name]==expected_rows,'Unexpected review-row mutation'
    elif name=='audit_log':assert after[name][:len(content)]==content and len(after[name])==len(content)+len(changes),'Audit history changed'
    else:assert after[name]==content,'Other table changed: '+name
   assert db.execute('PRAGMA integrity_check').fetchone()[0]=='ok';db.commit()
  else:after=before;db.rollback()
  counts=collections.Counter(x['status'] for x in sections.values())
  return {'mode':'apply' if apply else 'dry_run','language':m['language'],'manifest_sha256':manifest_sha,'before_snapshot_sha256':token,'after_snapshot_sha256':digest(after),'section_count':len(rows),'changes':changes,'target_status_counts':dict(counts),'audit_rows_before':len(before['audit_log']),'audit_rows_after':len(after['audit_log']),'users_sha256_before':digest(before['users']),'users_sha256_after':digest(after['users']),'protected_stage_assignment_and_timestamps_preserved':True,'backup_sha256':backup_sha}
 except:
  db.rollback();raise
 finally:db.close()
if __name__=='__main__':
 p=argparse.ArgumentParser();p.add_argument('--database',type=Path,required=True);p.add_argument('--manifest',type=Path,required=True);p.add_argument('--manifest-sha256',required=True);p.add_argument('--apply',action='store_true');p.add_argument('--expected-snapshot');p.add_argument('--backup-dir',type=Path);a=p.parse_args();print(json.dumps(refresh(a.database,a.manifest,a.manifest_sha256,a.apply,a.expected_snapshot,a.backup_dir),ensure_ascii=False,indent=2))
