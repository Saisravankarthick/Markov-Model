import os, random, torch, json, sys
from transformers import AutoTokenizer
M='/tmp/claude-0/s/279624689865/scratchpad/model/pleias-350m'; C=sys.argv[1]; OUT=sys.argv[2]; HOLD=set(sys.argv[3].split(','))
tok=AutoTokenizer.from_pretrained(M); eos=tok.eos_token_id; L=512
def blocks(files):
    ids=[]
    for f in files:
        for para in open(os.path.join(C,f),encoding='utf-8').read().split('\n\n'):
            ids += tok(para+'\n\n', add_special_tokens=False).input_ids
        ids.append(eos)
    return [ids[i:i+L] for i in range(0, len(ids)-L+1, L)], len(ids)
fs=sorted(os.listdir(C)); tr=[f for f in fs if f not in HOLD]; ho=[f for f in fs if f in HOLD]
btr,ntr=blocks(tr); bho,nho=blocks(ho); random.Random(1).shuffle(btr)
torch.save({'train':torch.tensor(btr),'held':torch.tensor(bho)}, OUT)
json.dump({'train_files':tr,'held_files':ho,'train_tokens':ntr,'held_tokens':nho,'blocks':len(btr)}, open(OUT+'.json','w'), indent=1)
print(ntr, nho, len(btr), len(bho))
