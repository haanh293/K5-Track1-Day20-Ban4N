"""Local-only inspection. Prints excerpts to the terminal, writes no learner text."""
import sys
import analyze as a

mode = sys.argv[1]
if mode == 'sample':
    start = int(sys.argv[2])
    rows = a.sample[start:start+100]
elif mode == 'pro':
    rows = a.valid([r for r in a.chat if r['ma_hv']==a.pro[int(sys.argv[2])]])
elif mode == 'unknown':
    rows = [r for r in a.chat if a.learn[r['ma_hv']]['nhom_lop'].startswith('(')]
elif mode == 'audit':
    for u,v,*_ in a.metrics['audit']:
        print(u,v,'duration',a.videos[v]['do_dai_giay'])
        for r in a.pairs[(u,v)]:
            print(r['su_kien'],r['cac_doan_da_xem'],r['tua_tu_giay'],r['tua_den_giay'])
    sys.exit()
else:
    rows = a.read('hand_label_sheet.csv')
for r in rows:
    print(r['ma_tin'],r.get('kieu',''),r['cau_hoc_vien_viet'].replace('\n',' ')[:600])
    if r.get('loi_ai_dang_duoc_tra_loi'):
        print('AI context',r['loi_ai_dang_duoc_tra_loi'][:170].replace('\n',' '))
    if mode in ('sample','pro'):
        previous=[p for p in a.chat if p['ma_hv']==r['ma_hv'] and p['video']==r['video'] and a.stamp(p)<a.stamp(r)]
        if previous:
            p=max(previous,key=a.stamp)
            from datetime import datetime
            if (datetime.fromisoformat(a.stamp(r))-datetime.fromisoformat(a.stamp(p))).total_seconds()<=2700:
                print('Previous',p['cau_hoc_vien_viet'][:140].replace('\n',' '))
        if mode=='pro': print('ANSWER',r['cau_ai_tra_loi'][:800].replace('\n',' '))
