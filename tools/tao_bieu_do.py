"""Biểu đồ SVG tự tạo từ số liệu trong notebook giảng dạy và ví dụ minh họa."""
from pathlib import Path
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.ticker import PercentFormatter
root=Path(__file__).resolve().parents[1]/'assets'/'figures'
root.mkdir(parents=True,exist_ok=True)
plt.rcParams.update({'font.family':'DejaVu Sans','font.size':11,'axes.spines.top':False,'axes.spines.right':False,'svg.fonttype':'none','figure.facecolor':'white','axes.labelcolor':'#26313e','text.color':'#26313e','xtick.color':'#26313e','ytick.color':'#26313e'})
blue='#2767aa'; mid='#637a90'; dark='#243446'; light='#e0e7ee'
def save(name):
    plt.tight_layout(pad=1.5)
    plt.savefig(root/name,format='svg',bbox_inches='tight',transparent=False)
    plt.close()

# Matrix
fig,ax=plt.subplots(figsize=(6.2,3.8))
mat=np.array([[60,10],[6,24]])
ax.imshow([[0.17,0.08],[0.08,0.17]],cmap='Blues',vmin=0,vmax=1)
for y in range(2):
 for x in range(2):
  k=[['TN','FP'],['FN','TP']][y][x]
  ax.text(x,y,f'{k}\n{mat[y,x]}',ha='center',va='center',fontsize=17,fontweight='bold',color=dark)
ax.set_xticks([0,1],['Bình thường','Có sự cố']);ax.set_yticks([0,1],['Bình thường','Có sự cố']);ax.set_xlabel('Mô hình dự báo');ax.set_ylabel('Thực tế');ax.set_xlim(-.5,1.5);ax.set_ylim(1.5,-.5)
for x in [-.5,.5,1.5]: ax.axvline(x,color='white',lw=3)
for y in [-.5,.5,1.5]: ax.axhline(y,color='white',lw=3)
save('confusion_matrix.svg')

# Illustrative PR tradeoff
fig,ax=plt.subplots(figsize=(7.2,3.9)); threshold=[.2,.4,.6,.8]; P=[.56,.66,.80,.90]; R=[.94,.87,.68,.35]
ax.plot(threshold,P,'o-',label='Precision',color=blue,lw=2);ax.plot(threshold,R,'s--',label='Recall',color=dark,lw=2)
ax.set(ylim=(0,1.04),xlim=(.13,.88),xlabel='Ngưỡng cảnh báo giả định',ylabel='Tỷ lệ (0–1)');ax.grid(alpha=.17);ax.legend(frameon=False,loc='center left');save('threshold_tradeoff.svg')

# Digital twin MAE
fig,ax=plt.subplots(figsize=(6.5,3.4)); bars=ax.barh(['Dự báo vật lý','Dự báo kết hợp ML'],[.2005,.0711],color=[mid,blue],height=.55)
ax.invert_yaxis();ax.set_xlabel('MAE (°C) — càng nhỏ càng tốt');ax.set_xlim(0,.245)
for b,v in zip(bars,[.2005,.0711]):ax.text(v+.005,b.get_y()+b.get_height()/2,f'{v:.4f} °C',va='center',fontsize=11)
save('digital_twin_mae.svg')

# Edge/cloud/split scatter
fig,ax=plt.subplots(figsize=(7,4.1)); labels=['Edge','Cloud','Split']; x=[3,53,36.8]; y=[.627,.851,.826]; ps=[3,53,56]
ax.scatter(x,y,s=[180,180,180],c=[mid,dark,blue],zorder=3)
for name,xx,yy,p95 in zip(labels,x,y,ps):
 ax.annotate(f'{name}  |  P95={p95} ms',(xx,yy),xytext=(8,8),textcoords='offset points',fontsize=10)
ax.set(xlim=(-6,83),ylim=(.55,.92),xlabel='Độ trễ trung bình giả định (ms)',ylabel='F1 của mô hình');ax.grid(alpha=.17);save('edge_cloud_split.svg')

fig,ax=plt.subplots(figsize=(6.9,3.7)); labels=['Random','Greedy','GA-Repair'];vals=[40.,29.6,56.8]
bars=ax.bar(labels,vals,color=[mid,light,blue],width=.52);ax.set_ylim(0,68);ax.set_ylabel('Acceptance Ratio (%)');ax.grid(axis='y',alpha=.15)
for b,v in zip(bars,vals):ax.text(b.get_x()+b.get_width()/2,v+1.2,f'{v:.1f}%',ha='center',fontsize=11)
save('nfv_acceptance.svg')

fig,ax=plt.subplots(figsize=(7,3.8));labels=['Bình thường','Cao điểm','Gộp'];vals=[.15,13.5,6.825]
bars=ax.bar(labels,vals,color=[light,blue,mid],width=.55);ax.set_ylabel('Burn Rate (lần mức cho phép)');ax.axhline(1,color=dark,linestyle='--',linewidth=1,label='Mốc 1×');ax.legend(frameon=False)
for b,v in zip(bars,vals):ax.text(b.get_x()+b.get_width()/2,v+.35,f'{v:g}',ha='center');ax.set_ylim(0,15.5)
save('slo_burn.svg')

fig,ax=plt.subplots(figsize=(7.3,4));xs=np.arange(3);w=.32;rule=[.708,.395,.507];rf=[.895,.895,.895]
ax.bar(xs-w/2,rule,width=w,label='Luật ngưỡng',color=mid);ax.bar(xs+w/2,rf,width=w,label='Random Forest',color=blue)
ax.set_xticks(xs,['Precision','Recall','F1']);ax.set_ylim(0,1.08);ax.set_ylabel('Giá trị trên Test');ax.legend(frameon=False,ncol=2);ax.grid(axis='y',alpha=.15)
for k,v in enumerate(rule):ax.text(k-w/2,v+.025,f'{v:.3f}',ha='center',fontsize=9)
for k,v in enumerate(rf):ax.text(k+w/2,v+.025,f'{v:.3f}',ha='center',fontsize=9)
save('risk_rule_rf.svg')

print('Created',len(list(root.glob('*.svg'))),'figures')
