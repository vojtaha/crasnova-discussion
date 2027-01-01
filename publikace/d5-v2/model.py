"""Reprodukce diskusniho experimentu CRASNOVA; Python 3 + matplotlib."""
from pathlib import Path
import csv
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.ticker import FuncFormatter
ROOT=Path(__file__).resolve().parent
G=ROOT/'grafy'
G.mkdir(exist_ok=True)
def simulate(k=1.5,price=100e6,price_growth=0):
    own=reserve=cost=0
    rows=[]
    for y in range(31):
        r=2*y; s=r*826884; p=k*s
        a=min(p,.2*s); tax=.21*(p-a); b=.2*(p-a-tax); c=.8*own*(p-a-tax-b)
        rev=a+tax+b+c; lost=r*342444
        def top(x):
            if not r: return 0
            return 2*(2*max(32296-x,0)+2*max(20185-x,0)+max(16148-x,0))+(12*(r-2)+14)*max(5000-x,0)
        free=rev-lost-top(0)
        repay=min(max(0,free),max(0,-reserve)); net=max(0,free-repay)
        val=price*(1+price_growth*y)
        purchase=min(.5*net,.02*val,(.5-own)*val)
        hold=.1*net
        lo,hi=0,20000*y/30
        for _ in range(60):
            mid=(lo+hi)/2
            if lost+1200*mid+top(mid)+purchase+hold+repay<=rev: lo=mid
            else: hi=mid
        saldo=rev-lost-1200*lo-top(lo)-purchase
        reserve+=saldo; cost+=purchase; own+=purchase/val
        hours=42.5-12.5*y/30
        capacity=(100-r)*hours/42.5+r*168/42.5
        rows.append(dict(rok=y,roboti=r,zamestnanci=100-r,verejny_podil_pct=own*100,hodiny_tydne=hours,kapacita_pct=capacity,nzp_kc=lo,verejne_prijmy=rev,vypadek_odvodu=lost,dorovnani=top(lo),odkup=purchase,saldo=saldo,rezerva=reserve,kumul_odkup=cost,saldo_bez_novych_mechanismu=.21*p-lost-top(0)))
    return rows
base=simulate()
with (ROOT/'vysledky.csv').open('w',encoding='utf-8',newline='') as f:
    w=csv.DictWriter(f,fieldnames=base[0]);w.writeheader();w.writerows(base)
plt.rcParams.update({'font.family':'DejaVu Sans','font.size':11,'axes.spines.top':False,'axes.spines.right':False,'axes.labelcolor':'#263b4b','xtick.color':'#344b58','ytick.color':'#344b58','text.color':'#122a39','axes.edgecolor':'#c6d1d6','figure.facecolor':'#ffffff','axes.facecolor':'#ffffff'})
teal='#087d7b'; blue='#3561a2'; orange='#b45330'; green='#267448'; gray='#62747d'; y=[x['rok'] for x in base]
def series(key,rows=base): return [x[key] for x in rows]
def style(ax,xlabel='Rok transformace'):
    ax.set_xlabel(xlabel);ax.grid(axis='y',color='#dfe6e9',linewidth=.8);ax.set_axisbelow(True)
def foot(fig,s='CRASNOVA • pracovní simulace, nikoli předpověď • ceny roku 2025'):
    fig.text(.055,.025,s,color=gray,fontsize=9)
def save(fig,name):
    fig.savefig(G/name,dpi=180,bbox_inches='tight',pad_inches=.25);plt.close(fig)
fig,ax=plt.subplots(figsize=(9,4.7))
ax.plot(y,series('zamestnanci'),color=blue,lw=2.7,label='Zaměstnanci (%)')
ax.plot(y,series('roboti'),color=orange,lw=2.7,label='Robotizace (%)')
ax.plot(y,series('verejny_podil_pct'),color=teal,lw=2.7,label='Veřejné vlastnictví (%)')
ax.set_ylim(0,105);ax.set_ylabel('Podíl (%)');style(ax);ax.legend(loc='center left',frameon=False)
ax.set_title('Robotizace a budování veřejného majetku',loc='left',fontweight='bold',pad=14)
fig.subplots_adjust(bottom=.18);foot(fig);save(fig,'01_transformace.png')
fig,ax=plt.subplots(figsize=(9,4.7))
for k,price,c,label in [(1,100e6,orange,'Nižší výnos: 1×'),(1.5,100e6,teal,'Základní: 1,5×'),(2,100e6,blue,'Vyšší výnos: 2×'),(1.5,200e6,gray,'Dvojnásobná cena podniku')]:
    ax.plot(y,series('nzp_kc',simulate(k,price)),lw=2.5,color=c,label=label)
ax.axhline(20000,ls='--',color='#7b8790',label='Konečný cíl 20 000 Kč')
ax.set_ylim(0,22500);ax.set_ylabel('Kč / osoba / měsíc');style(ax)
ax.yaxis.set_major_formatter(FuncFormatter(lambda x,pos:f'{x:,.0f}'.replace(',',' ')))
ax.legend(loc='upper left',frameon=True,framealpha=1,facecolor='white',edgecolor='none',fontsize=9)
ax.set_title('Základní příjem závisí na výnosech a ceně majetku',loc='left',fontweight='bold',pad=14)
fig.subplots_adjust(bottom=.18);foot(fig);save(fig,'02_prijem_a_citlivost.png')
fig,ax=plt.subplots(figsize=(9,4.7))
ax.plot(y,[v/1e6 for v in series('rezerva')],lw=2.8,color=teal,label='Kumulovaná finanční rezerva')
ax.plot(y,[v/1e6 for v in series('kumul_odkup')],lw=2.8,color=blue,label='Kumulované nákupy podílů')
ax.set_ylabel('Mil. Kč');style(ax);ax.legend(loc='upper left',frameon=False)
ax.set_title('Majetek fondu a finanční rezerva',loc='left',fontweight='bold',pad=14)
fig.subplots_adjust(bottom=.18);foot(fig);save(fig,'03_rezervy_a_majetek.png')
fig,axs=plt.subplots(1,2,figsize=(10,4.4),gridspec_kw={'width_ratios':[1.15,1]})
ax=axs[0];ax.plot(y,series('hodiny_tydne'),color=blue,lw=2.8);ax.set_ylim(25,45);ax.set_ylabel('Hodin týdně');style(ax);ax.set_title('Pracovní doba člověka',loc='left',fontweight='bold')
ax=axs[1];ax.plot(y,series('kapacita_pct'),color=teal,lw=2.8);ax.set_ylim(0,300);ax.set_ylabel('Kapacita (% výchozího stavu)');style(ax);ax.set_title('Teoretická výrobní kapacita',loc='left',fontweight='bold')
fig.subplots_adjust(bottom=.21,wspace=.36);foot(fig,'CRASNOVA • teoretické hodiny bez odstávek a omezení odbytu');save(fig,'04_pracovni_doba_a_kapacita.png')
# separate square FB image; a two-panel chart with direct numbers
fig=plt.figure(figsize=(8,8),facecolor='#f4f8f8')
fig.text(.08,.947,'CRASNOVA',fontsize=15,fontweight='bold',color=teal)
fig.text(.08,.895,'Robotizace a základní příjem',fontsize=24,fontweight='bold')
fig.text(.08,.855,'Model 100 osob • třicetiletá transformace',fontsize=12,color=gray)
ax=fig.add_axes([.12,.49,.79,.30],facecolor='#f4f8f8')
ax.plot(y,series('nzp_kc'),lw=3.5,color=teal);ax.fill_between(y,series('nzp_kc'),alpha=.11,color=teal)
ax.axhline(20000,color=gray,ls='--',lw=1.1)
ax.set_ylim(0,23000);ax.set_xlim(0,30);ax.set_yticks([0,5000,10000,15000,20000]);ax.set_xticks([0,10,20,30]);ax.yaxis.set_major_formatter(FuncFormatter(lambda x,pos:f'{x/1000:g} tis.' if x else '0'));style(ax)
ax.set_title('Modelovaný základní příjem (Kč / měsíc)',loc='left',fontsize=12,fontweight='bold',pad=9)
ax.annotate('19 885 Kč',xy=(30,base[-1]['nzp_kc']),xytext=(28,21800),ha='right',fontweight='bold',color=teal,fontsize=13)
ax=fig.add_axes([.25,.14,.66,.235],facecolor='#f4f8f8')
vals=[base[-1]['saldo_bez_novych_mechanismu']/1e6,base[-1]['saldo']/1e6];bars=ax.barh([0,1],vals,color=[orange,teal],height=.48);ax.axvline(0,color=gray,lw=1);ax.set_xlim(-11,7);ax.set_yticks([0,1],['Bez nových\nmechanismů','CRASNOVA']);ax.tick_params(axis='y',length=0);ax.set_xlabel('Mil. Kč za rok');ax.invert_yaxis();ax.set_title('Dodatečné saldo ve 30. roce',loc='left',fontsize=12,fontweight='bold',pad=9)
for i,v in enumerate(vals):ax.text(v+(.25 if v>=0 else -.25),i,f'{v:+.2f}'.replace('.',','),ha='left' if v>=0 else 'right',va='center',color=teal if v>=0 else orange,fontweight='bold',fontsize=12)
ax.spines[['left','bottom']].set_visible(False)
fig.text(.08,.06,'Výsledek hypotetického scénáře, nikoli předpověď české ekonomiky.',fontsize=10,color=gray)
fig.text(.08,.035,'Předpoklad: dodatečný zisk 1,5× mzdové úspory; 60 % robotizace.',fontsize=9,color=gray)
fig.savefig(ROOT/'CRASNOVA_FB_graf.png',dpi=180);plt.close(fig)
print(base[-1])
