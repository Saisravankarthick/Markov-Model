import time, torch
from transformers import AutoModelForCausalLM, AutoTokenizer
M='/tmp/claude-0/s/279624689865/scratchpad/model/pleias-350m'
torch.set_num_threads(4)
tok=AutoTokenizer.from_pretrained(M); model=AutoModelForCausalLM.from_pretrained(M, torch_dtype=torch.float32)
print('params', sum(p.numel() for p in model.parameters())/1e6, 'layers', model.config.num_hidden_layers, 'dtype in file', model.config.torch_dtype)
prompt="I was born in a small town on the Mississippi, and the first thing I remember is"
ids=tok(prompt, return_tensors='pt').input_ids
t=time.time(); out=model.generate(ids, max_new_tokens=80, do_sample=True, temperature=0.8, top_p=0.95, repetition_penalty=1.15)
print('gen s', round(time.time()-t,1)); print(repr(tok.decode(out[0], skip_special_tokens=True)))
txt=open('/tmp/claude-0/s/279624689865/scratchpad/corpus/clean/twain/pg74.txt').read()
x=tok(txt[:20000], return_tensors='pt').input_ids[:, :512]
for mode in ('full','top8'):
    for n,p in model.named_parameters():
        p.requires_grad = mode=='full' or any(f'layers.{i}.' in n for i in range(model.config.num_hidden_layers-8, model.config.num_hidden_layers)) or 'norm' in n
    opt=torch.optim.AdamW([p for p in model.parameters() if p.requires_grad], lr=1e-5)
    for i in range(3):
        t=time.time(); loss=model(x.repeat(2,1), labels=x.repeat(2,1)).loss; loss.backward(); opt.step(); opt.zero_grad()
        print(mode, 'step', i, 'loss', round(loss.item(),3), 'sec', round(time.time()-t,1), 'tokens/s', round(1024/(time.time()-t)))
