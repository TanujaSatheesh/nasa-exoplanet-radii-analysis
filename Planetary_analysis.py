import numpy as np 
import pandas as pd
import matplotlib.pyplot as pl
df=pd.read_csv("planet.csv",comment='#')
df=df[df['pl_rade']<30]
x=df['pl_eqt']
y=df['pl_rade']
pl.scatter(x,y,color='y',label='Planets')
pl.title("Equilibrium temperature vs Planet radius")
pl.xticks(rotation=45)
pl.xlabel("Equilibrium Temperature(k)",color='b')
pl.ylabel("Planet radius (Earth radii)",color='purple')
pl.legend()
pl.tight_layout()
pl.savefig("planet_scatter.png")
pl.show()
