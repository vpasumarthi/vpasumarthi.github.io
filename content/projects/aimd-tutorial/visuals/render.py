"""Render tutorial analysis extracts. Run from any directory with numpy and matplotlib.
See provenance.txt for sources, licenses, exact notebook cells and limitations.
Blue/orange distinguish oxygen/hydrogen; purple marks synthetic teaching data.
"""
from pathlib import Path
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import numpy as np
ROOT=Path(__file__).resolve().parent
BLUE,ORANGE,PURPLE='#1565C0','#E65100','#6B4C9A'
def save(fig,name):
 for ext in ['png','pdf']:
  fig.savefig(ROOT/f'{name}.{ext}',dpi=300,bbox_inches='tight',facecolor='white')
 plt.close(fig)
def main():
 plt.rcParams.update({'font.size':12,'axes.labelsize':12,'xtick.labelsize':11,'ytick.labelsize':11,'axes.spines.top':False,'axes.spines.right':False})
 d=np.loadtxt(ROOT/'pt-water-density.csv',delimiter=',',skiprows=1)
 fig,ax=plt.subplots(figsize=(6,4))
 ax.plot(d[:,0],d[:,1],color=BLUE,label='Oxygen')
 ax.plot(d[:,0],d[:,2],color=ORANGE,label='Hydrogen')
 ax.set(xlabel='Distance above top Pt plane (Å)',ylabel='Number density (Å⁻³)',xlim=(0,20),title='Published Pt-water trajectory')
 ax.legend(frameon=False);fig.tight_layout();save(fig,'pt-water-density')
 d=np.loadtxt(ROOT/'synthetic-profile.csv',delimiter=',',skiprows=1)
 fig,ax=plt.subplots(figsize=(6,4))
 ax.plot(d[:,0],d[:,1],'o-',color=PURPLE,label='Integrated gradient')
 ax.fill_between(d[:,0],d[:,1]-d[:,2],d[:,1]+d[:,2],color=PURPLE,alpha=.2,label='±1 propagated standard error')
 ax.set(xlabel='Constrained O–H distance (Å)',ylabel='Illustrative relative free energy',title='SYNTHETIC • workflow demonstration')
 ax.legend(frameon=False,fontsize=9);fig.tight_layout();save(fig,'synthetic-profile')
if __name__=='__main__':main()
