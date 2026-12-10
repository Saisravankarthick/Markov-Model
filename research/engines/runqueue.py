"""Run author trainings in order within one time budget. Usage: queue.py minutes"""
import sys, os, time, subprocess, json
D=os.path.dirname(os.path.abspath(__file__)); budget=float(sys.argv[1])*60; t0=time.time()
JOBS=[('twain',1,0,'I was born in a small town on the Mississippi, and the first thing I remember is'),
      ('tagore',3,0,'In the morning I went down to the river, and'),
      ('wilde',2,0,'Lady Harriet put down her teacup and said,'),
      ('poe',2,0,'It was late in the autumn of the year when I first entered the house of'),
      ('shakespeare',1,0,'Enter the KING and a MESSENGER.\n\nKING.'),
      ('dickens',1,2000000,'It was the coldest winter that London had known for thirty years, and')]
for name,ep,cap,prompt in JOBS:
    run=os.path.join(D,f'{name}-run'); data=os.path.join(D,f'{name}.pt')
    if os.path.exists(os.path.join(run,'DONE')): continue
    if not os.path.exists(data): print('missing data for',name, flush=True); break
    left=(budget-(time.time()-t0))/60
    if left<8: break
    print('training',name,'for up to',round(left),'min', flush=True)
    subprocess.run([sys.executable, os.path.join(D,'train.py'), data, run, str(left-3), str(ep), str(cap)], env=dict(os.environ, PROMPT=prompt))
    if not os.path.exists(os.path.join(run,'DONE')): break
print('queue stop after', round((time.time()-t0)/60), 'min', flush=True)
