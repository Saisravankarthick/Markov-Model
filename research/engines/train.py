"""Full fine-tune with resume. Usage: train.py data.pt outdir max_minutes"""
import sys, os, time, math, json, torch
from transformers import AutoModelForCausalLM, AutoTokenizer
torch.set_num_threads(4); torch.manual_seed(0)
M='/tmp/claude-0/s/279624689865/scratchpad/model/pleias-350m'
data=torch.load(sys.argv[1]); out=sys.argv[2]; budget=float(sys.argv[3])*60; os.makedirs(out, exist_ok=True)
tr=data['train']; held=data['held'][:24]
MB, ACC, LR, WARM = 2, 4, 5e-5, 20          # 2x512 tokens per micro-batch, 4096 tokens per step
total=len(tr)//(MB*ACC)
ck=os.path.join(out,'ckpt'); state={'step':0}
tok=AutoTokenizer.from_pretrained(M)
model=AutoModelForCausalLM.from_pretrained(ck if os.path.exists(ck) else M, dtype=torch.float32)
opt=torch.optim.AdamW(model.parameters(), lr=LR, weight_decay=0.0)
if os.path.exists(ck):
    state=json.load(open(os.path.join(ck,'state.json'))); opt.load_state_dict(torch.load(os.path.join(ck,'opt.pt')))
def lr_at(s): return LR*min(1,(s+1)/WARM)*0.5*(1+math.cos(math.pi*min(1,s/total)))*0.9+LR*0.1*min(1,(s+1)/WARM)
@torch.no_grad()
def held_loss():
    model.eval(); l=sum(model(held[i:i+4],labels=held[i:i+4]).loss.item() for i in range(0,len(held),4))/math.ceil(len(held)/4); model.train(); return l
@torch.no_grad()
def sample(p):
    model.eval(); ids=tok(p,return_tensors='pt').input_ids
    o=model.generate(ids,max_new_tokens=90,do_sample=True,temperature=0.8,top_p=0.95,repetition_penalty=1.15); model.train()
    return tok.decode(o[0],skip_special_tokens=True)
def save():
    model.save_pretrained(ck); torch.save(opt.state_dict(), os.path.join(ck,'opt.pt')); json.dump(state, open(os.path.join(ck,'state.json'),'w'))
log=open(os.path.join(out,'log.txt'),'a'); t0=time.time()
if state['step']==0: print(f'start total_steps={total} held_loss={held_loss():.3f}', file=log, flush=True)
model.train()
while state['step'] < total and time.time()-t0 < budget:
    s=state['step']
    for g in opt.param_groups: g['lr']=lr_at(s)
    tl=0
    for a in range(ACC):
        i=(s*ACC+a)*MB; x=tr[i:i+MB]; loss=model(x,labels=x).loss/ACC; loss.backward(); tl+=loss.item()
    torch.nn.utils.clip_grad_norm_(model.parameters(),1.0); opt.step(); opt.zero_grad(); state['step']=s+1
    if (s+1)%10==0: print(f'step {s+1}/{total} loss {tl:.3f} lr {lr_at(s):.2e} min {(time.time()-t0)/60:.1f}', file=log, flush=True)
    if (s+1)%60==0:
        save(); print(f'== saved step {s+1} held_loss {held_loss():.3f}\n'+sample('I was born in a small town on the Mississippi, and the first thing I remember is'), file=log, flush=True)
save(); print(f'== stopped at step {state["step"]} held_loss {held_loss():.3f}', file=log, flush=True)
