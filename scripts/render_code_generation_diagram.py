#!/usr/bin/env python3
"""Render the code generation tiers and run stages, and the standalone Mermaid source, from one graph."""
from pathlib import Path
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch

ROOT=Path(__file__).resolve().parents[1]
# Inputs and stages (blue) and the three placement lanes with the verdict each can end in (grey). The sizes are those of
# the MSI Raider profile: 24 GiB of VRAM, a 22 GiB GPU budget and a 52 GiB host budget (46 GiB under WSL2).
NODES={
 'artifact':('Locked artifact:\nweight bytes and hashes',.18,.91,True),
 'rule':('Tier rule: the case states a tier,\nthe plan checks it against the lock',.50,.91,True),
 'profile':('Hardware profile and OS:\nVRAM, GPU budget, host RAM budget',.82,.91,True),
 'invram':('small: up to 6 GiB\nmedium: up to 12 GiB\nlarge: up to 18.7 GiB',.18,.745,True),
 'xlarge':('xlarge: above 24 GiB,\nup to 74 GiB (68 under WSL2)',.50,.745,True),
 'xxlarge':('2xlarge: above 74 GiB\n(68 under WSL2)',.82,.745,True),
 'control':('control lane: every layer on the GPU\nverdict in_vram or not_in_vram',.18,.575,False),
 'offload':('offload lane: GPU layers and host RAM\nverdict offloaded_resident,\noffloaded_paging or offloaded_unknown',.50,.575,False),
 'disk':('disk lane: weights read from the\ndrive while it runs; verdict disk_streamed,\ndisk_unobserved or load_failed',.82,.575,False),
 'run':('Managed server on the locked file:\nfrozen suite, warmups and measured requests,\nstatic checks of every reply',.50,.405,True),
 'grade':('Isolated container, after the server stopped:\nhidden tests of the saved programs',.50,.245,True),
 'report':('Report row for each job: tier, placement verdict,\nstatic checks, hidden tests passed, speed',.50,.09,True),
}
EDGES=[('artifact','rule'),('profile','rule'),('rule','invram'),('rule','xlarge'),('rule','xxlarge'),
       ('invram','control'),('xlarge','offload'),('xxlarge','disk'),('control','run'),('offload','run'),('disk','run'),
       ('run','grade'),('grade','report')]
W,H=.29,.11


def edge_point(x,y,tx,ty):
    """Where the line from a box centre towards (tx, ty) leaves the box."""
    dx,dy=tx-x,ty-y
    t=min((W/2+.008)/abs(dx) if dx else 9,(H/2+.008)/abs(dy) if dy else 9)
    return x+dx*t,y+dy*t


fig,ax=plt.subplots(figsize=(13,11));ax.set_xlim(0,1);ax.set_ylim(0,1);ax.axis('off')
for a,b in EDGES:
 _,x1,y1,_=NODES[a];_,x2,y2,_=NODES[b]
 ax.annotate('',xy=edge_point(x2,y2,x1,y1),xytext=edge_point(x1,y1,x2,y2),zorder=1,
             arrowprops={'arrowstyle':'->','color':'#64748b','lw':1.7})
for label,x,y,stage in NODES.values():
 ax.add_patch(FancyBboxPatch((x-W/2,y-H/2),W,H,boxstyle='round,pad=0.008',facecolor='#edf4fc' if stage else '#f5f5f4',
                             edgecolor='#3265a8' if stage else '#78716c',linewidth=1.4,zorder=2))
 ax.text(x,y,label,ha='center',va='center',fontsize=9.5,color='#173452' if stage else '#292524',zorder=3)
ax.text(.5,.995,'Sizes are weight bytes of the locked artifact on the MSI Raider profile. Weights between 18.7 and 24 GiB belong to no tier: '
        'they fill the GPU without room for the cache.',ha='center',va='top',fontsize=9.5,color='#475569')
fig.tight_layout();fig.savefig(ROOT/'diagrams/code-generation-tiers.png',dpi=150,metadata={'Software':'llm-eval'});plt.close(fig)
source=('# Code generation tiers\n\nHow the [code generation experiment](../experiments/code-generation/README.md) places a model '
        'in one of five tiers by the weight bytes of its locked artifact, which lane each tier runs in and the verdict it can end '
        'in, and the stages every measured job passes. The sizes are those of the MSI Raider profile.\n\n```mermaid\nflowchart TD\n')
for key,(label,_,_,_) in NODES.items():source+='  '+key+'["'+label.replace('\n',' ')+'"]\n'
for a,b in EDGES:source+=f'  {a} --> {b}\n'
(ROOT/'diagrams/code-generation-tiers.md').write_text(source+'```\n\n[View PNG rendering](code-generation-tiers.png).\n',encoding='utf-8',newline='\n')
