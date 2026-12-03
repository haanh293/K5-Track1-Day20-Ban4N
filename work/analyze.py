"""Reproduce the lab's numerical analysis using only the Python standard library."""
import csv
import json
import random
from collections import Counter, defaultdict
from datetime import datetime, timedelta
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / 'work'
def read(name):
    with (ROOT / 'data' / name).open(encoding='utf-8-sig', newline='') as f:
        return list(csv.DictReader(f))

learn = {r['ma_hv']: r for r in read('01_learners.csv')}
sessions = read('02_app_sessions.csv')
videos = {r['video']: r for r in read('03_videos.csv')}
events = read('04_video_events.csv')
chat = read('05_tutor_chat.csv')
peers = read('06_ai_classmate_messages.csv')
entries = read('07_notebook_entries.csv')
notes = read('08_notebook_events.csv')
excluded = {u for u,r in learn.items() if r['nhom_lop'] in ('dev','labcoach-k3')}
kept = set(learn) - excluded
START, END, LAUNCH = '2026-10-07', '2026-11-30 23:59:59', '2026-11-17'
def stamp(r):
    return r.get('thoi_diem_vn', r.get('tao_luc_vn',''))
def valid(rows, start=START, users=kept):
    return [r for r in rows if r['ma_hv'] in users and start <= stamp(r) <= END]
def button(r):
    t = r['cau_hoc_vien_viet'].lower().strip()
    return t.startswith('giải thích giúp mình đoạn này trong bài giảng:') or t.rstrip('?.! ') == 'vì sao mình chọn sai câu này'
def union_length(parts, duration):
    merged = []
    for a,b in sorted(parts):
        a,b = max(0,a), min(duration,b)
        if b <= a:
            continue
        if merged and a <= merged[-1][1]:
            merged[-1][1] = max(merged[-1][1],b)
        else:
            merged.append([a,b])
    return sum(b-a for a,b in merged)

all_rows = sessions + events + chat + peers + notes + entries
# AI classmate impressions alone are passive exposure. Active requires a learner action.
action_rows = sessions + events + chat + notes + entries
active = {r['ma_hv'] for r in valid(action_rows)}
days = defaultdict(set)
for r in valid(action_rows):
    days[r['ma_hv']].add(stamp(r)[:10])
pairs = defaultdict(list)
for r in valid(events):
    pairs[(r['ma_hv'],r['video'])].append(r)
coverage, ended, complete_at = {}, set(), {}
for key, rows in pairs.items():
    d = videos.get(key[1],{}).get('do_dai_giay')
    if any(r['su_kien']=='video_ended' for r in rows):
        ended.add(key)
    if not d:
        continue
    parts=[]
    for r in sorted(rows,key=stamp):
        for part in r['cac_doan_da_xem'].split(';'):
            if part.strip():
                a,b=map(float,part.split('-'))
                parts.append((a,b))
        cov=union_length(parts,float(d))/float(d)
        if cov>=.8 and key not in complete_at:
            complete_at[key]=stamp(r)
    coverage[key]=cov
complete={k for k,v in coverage.items() if v>=.8}
complete_users={u for u,v in complete}
written=valid(entries,LAUNCH)
writers={r['ma_hv'] for r in written if r['hoc_vien_viet'].strip()}
openers={r['ma_hv'] for r in valid(notes,LAUNCH) if r['su_kien']=='so_hieu_bai_opened'}
launch_active={r['ma_hv'] for r in valid(action_rows,LAUNCH)}
typed=Counter(r['ma_hv'] for r in valid(chat) if not button(r))
replies=Counter(r['ma_hv'] for r in valid(chat) if r['kieu']=='reply')
finished=Counter(u for u,v in complete)
idea_counts=Counter(r['ma_hv'] for r in written if r['hoc_vien_viet'].strip())
groups={}
for u in active:
    if len(days[u])>=3 and (typed[u]>=3 or idea_counts[u]>=1):
        groups[u]='Chủ động'
    elif len(days[u])>=3:
        groups[u]='Học đều'
    else:
        groups[u]='Ghé qua'
pro=sorted((u for u,g in groups.items() if g=='Chủ động'),key=lambda u:(-typed[u],-len(days[u]),u))[:4]
first={u:min(days[u]) for u in active}
eligible={u for u in active if first[u]<='2026-11-23'}
activated=set()
retained=set()
for u in eligible:
    start=datetime.fromisoformat(first[u])
    times=[datetime.fromisoformat(t) for (who,v),t in complete_at.items() if who==u]
    if any(start<=t<start+timedelta(days=7) for t in times): activated.add(u)
    if any(start+timedelta(days=7)<=t<start+timedelta(days=14) for t in times) and first[u]<='2026-11-16': retained.add(u)
retention_base={u for u in activated if first[u]<='2026-11-16'}
retained &= retention_base
weekly=defaultdict(set)
week_start=datetime.fromisoformat(START)
week_start-=timedelta(days=week_start.weekday())
while week_start.strftime('%Y-%m-%d') <= END[:10]:
    weekly[week_start.strftime('%Y-%m-%d')]
    week_start+=timedelta(days=7)
for (u,v),t in complete_at.items():
    dt=datetime.fromisoformat(t)
    monday=(dt-timedelta(days=dt.weekday())).strftime('%Y-%m-%d')
    weekly[monday].add(u)
daily_notes=[]
for day in sorted({stamp(r)[:10] for r in valid(notes,LAUNCH)} | {stamp(r)[:10] for r in written}):
    rr=[r for r in valid(notes,LAUNCH) if stamp(r).startswith(day)]
    daily_notes.append([day,len({r['ma_hv'] for r in rr if r['su_kien']=='so_hieu_bai_opened'}),len({r['ma_hv'] for r in written if stamp(r).startswith(day) and r['hoc_vien_viet'].strip()}),len({r['ma_hv'] for r in rr if r['su_kien']=='so_hieu_bai_reviewed' and float(r['lan_nho_nhan_xet'] or 0)>=2})])
group_table=[]
for g in ['Ghé qua','Học đều','Chủ động']:
    us={u for u in active if groups[u]==g}
    group_table.append([g,len(us),round(len(us)/len(active)*100,2),sum(finished[u] for u in us),sum(typed[u] for u in us),sum(replies[u] for u in us),len(us & writers)])
sample=random.Random(20).sample(valid(chat),300)
sample50=random.Random(50).sample(valid(chat),50)
audit=random.Random(20).sample(sorted(coverage),10)
pro_details=[]
for u in pro:
    learner_chat=valid([r for r in chat if r['ma_hv']==u])
    learner_events=valid([r for r in events if r['ma_hv']==u])
    learner_notes=valid([r for r in notes if r['ma_hv']==u],LAUNCH)
    positions=[]
    for key,rows in pairs.items():
        if key[0]!=u or key not in coverage or coverage[key]>=.8:
            continue
        ends=[float(part.split('-')[1]) for r in rows for part in r['cac_doan_da_xem'].split(';') if part.strip()]
        if ends:
            duration=float(videos[key[1]]['do_dai_giay'])
            positions.append({'video':key[1],'recorded_until':max(stamp(r) for r in rows),
                              'furthest_second':round(min(duration,max(ends)),1),
                              'duration':duration,'coverage_pct':round(coverage[key]*100,2)})
    recent_incomplete=max(positions,key=lambda p:p['recorded_until']) if positions else None
    pro_details.append({'ma_hv':u,'chat_all_history':sum(r['ma_hv']==u for r in chat),
                        'chat_window':len(learner_chat),'video_event_rows':len(learner_events),
                        'notebook_event_rows':len(learner_notes),'notebook_events':dict(Counter(r['su_kien'] for r in learner_notes)),
                        'chat_with_position':sum(bool(r['vi_tri_trong_video_giay']) for r in learner_chat),
                        'pause_flush_rows':sum(r['ly_do_ghi']=='pause' for r in learner_events),
                        'hidden_flush_rows':sum(r['ly_do_ghi']=='hidden' for r in learner_events),
                        'seek_rows':sum(r['su_kien']=='video_seeked' for r in learner_events),
                        'recent_incomplete':recent_incomplete})
metrics={
 'period':[START,END], 'accounts':len(learn),'excluded':len(excluded),'kept':len(kept),
 'groups_raw':dict(Counter(r['nhom_lop'] for r in learn.values())),
 'active':len(active),'active_unfiltered':len({r['ma_hv'] for r in valid(action_rows,users=set(learn))}),
 'active_all_history':len({r['ma_hv'] for r in valid(action_rows,'0000')}),
 'sessions_only_active':len({r['ma_hv'] for r in valid(sessions)}),
 'no_trace':len(kept-{r['ma_hv'] for r in valid(all_rows,'0000')}),
 'pairs':len(pairs),'known_pairs':len(coverage),'complete_pairs':len(complete), 'ended_pairs':len(ended),
 'ended_known':len(ended & set(coverage)),'ended_but_incomplete':len((ended & set(coverage))-complete),
 'complete_users':len(complete_users),'viewers':len({u for u,v in pairs}),
 'writers':len(writers),'openers':len(openers),'launch_active':len(launch_active),
 'notebook_entries':len(written),'review_repeated_entries':sum(int(r['so_lan_nho_nhan_xet'] or 0)>=2 for r in written),
 'ai_any_users':len({r['ma_hv'] for r in valid(chat)}),'ai_typed_users':len(typed),
 'chat_rows':len(valid(chat)),'button_rows':sum(button(r) for r in valid(chat)),
 'activation':[len(activated),len(eligible)],'retention':[len(retained),len(retention_base)],
 'return_days':sum(len(days[u])>=2 for u in active),
 'return_sessions':sum(n>=2 for n in Counter(r['ma_hv'] for r in valid(sessions) if r['su_kien']=='session_started').values()),
 'weekly':{k:len(v) for k,v in sorted(weekly.items())},'groups':group_table,'pro':pro,'pro_details':pro_details,
 'audit':[[u,v,round(coverage[(u,v)],5),(u,v) in ended] for u,v in audit],
 'sample':[r['ma_tin'] for r in sample], 'sample50':[r['ma_tin'] for r in sample50],
 'weekday_actions':dict(sorted(Counter(datetime.fromisoformat(stamp(r)).weekday() for r in valid(action_rows)).items())),
 'hours':dict(sorted(Counter(datetime.fromisoformat(stamp(r)).hour for r in valid(action_rows)).items())),
 'day_learning_dates':{str(d):sorted({stamp(r)[:10] for r in valid(events) if r['ngay_hoc']==str(d)}) for d in [1,8,12]},
 'median_active_days':sorted(len(days[u]) for u in active)[len(active)//2],
 'notes_daily':daily_notes,
 'coverage_curve':[[p,sum(c>=p/100 for c in coverage.values())] for p in range(0,101,10)],
 'hypothesis_video_ai':[[name,len(us),len(us & complete_users)] for name,us in [('Tự viết',set(typed)),('Không tự viết',active-set(typed))]],
}
(OUT/'summary.json').write_text(json.dumps(metrics,ensure_ascii=False,indent=2),encoding='utf-8')
if __name__=='__main__':
    print(json.dumps({k:v for k,v in metrics.items() if k not in ['sample','sample50','day_learning_dates','hours','notes_daily']},ensure_ascii=False,indent=2))
