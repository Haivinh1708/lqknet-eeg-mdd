import matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt, numpy as np
plt.rcParams.update({'font.family':'serif','font.serif':['TeX Gyre Termes','Liberation Serif'],'font.size':9})
models=['Random Forest','MLP','MCTNet','ResNet-34','LQKNET']
cv5=[[[22,7],[3,29]],[[25,4],[3,29]],[[23,6],[4,28]],[[23,6],[3,29]],[[26,3],[1,31]]]
loso=[[[21,8],[3,29]],[[25,4],[3,29]],[[25,4],[4,28]],[[24,5],[6,26]],[[27,2],[1,31]]]
fig,ax=plt.subplots(2,5,figsize=(7.1,3.15))
for r,(name,data) in enumerate([('5-fold CV',cv5),('LOSO',loso)]):
    for c,m in enumerate(models):
        a=ax[r,c]; M=np.array(data[c]); acc=np.trace(M)/M.sum()*100
        a.imshow(M,cmap='Blues',vmin=0,vmax=32)
        for i in range(2):
            for j in range(2):
                a.text(j,i,str(M[i,j]),ha='center',va='center',fontsize=10,fontweight='bold',color='white' if M[i,j]>16 else '#1a1a1a')
        a.set_xticks([0,1]); a.set_yticks([0,1]); a.set_xticklabels(['H','MDD'],fontsize=8); a.set_yticklabels(['H','MDD'],fontsize=8)
        a.tick_params(length=0)
        t=f"{m}\n{np.trace(M)}/61 ({acc:.1f}%)"
        a.set_title(t,fontsize=8.5,fontweight='bold' if m=='LQKNET' else 'normal',color='#B22222' if m=='LQKNET' else 'black')
        if c==0: a.set_ylabel(f"{name}\nThực tế",fontsize=8.5)
        if r==1: a.set_xlabel('Dự đoán',fontsize=8)
        for s in a.spines.values(): s.set_linewidth(1.6 if m=='LQKNET' else .6); s.set_color('#B22222' if m=='LQKNET' else 'black')
plt.tight_layout(pad=0.3,w_pad=0.6,h_pad=0.6)
plt.savefig('/home/claude/rep/figs/cm_grid.png',dpi=300)
