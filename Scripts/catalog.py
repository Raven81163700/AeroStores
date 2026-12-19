"""All sizes are visual references in metres. No aircraft stations or rig."""
from pathlib import Path
import csv
D=Path(__file__).resolve().parent
ROOT=D.parent
items={}
for row in csv.DictReader((D/'profiles.csv').open(encoding='utf-8-sig')):
    name=row['variant']
    items[name]=[row['weapon'],float(row['length_m']),float(row['diameter_m']),float(row['span_m'].split()[0]),row['confidence'],row['source']]
for v,base in [('PL-5E_Blue','PL-5E'),('PL-8_Trainer','PL-8A'),('PL-12_Blue','PL-12'),('PL-8A_Clear','PL-8A')]:
    items[v]=items[base].copy()
items['PL-12_Blue'][-1]='S01/S29'
items['PL-8A_Clear'][-1]='S05/S26'
for v,base in [('Trial_Red','PL-8A'),('Trial_Blue','PL-5B')]:
    items[v]=items[base][:4]+['C','J7FS_later_two_stores_crop.jpg']
extras=[
('FYC1400',5.22,.685,'S03/S06'),('KZ900_Study',3.65,.42,'S02'),('Bomb_250_Class',2.22,.325,'J8DF-P03'),('RocketPod_Study',1.68,.35,'Report 2.4.3'),('Type23-3_Muzzle',.385,.16,'J8II_ACT_gun_closeup.jpg'),
('Beam_Light',1.46,.09,'S16/S18'),('Beam_High',1.63,.12,'S05/S23'),('Beam_Heavy',1.85,.14,'S01/S30'),('Beam_Tank',1.32,.16,'S03/S06'),('Rack_Bomb',1.08,.14,'loadouts.csv'),('Adapter_Pod',1.18,.15,'S02'),
('Rail_Light',2.11,.085,'S16'),('Rail_Wide',2.18,.10,'S05/S22'),('Rail_Heavy',2.41,.135,'S01/S30'),('Tag_Red',.37,.04,'S30')]
for i,(v,l,d,s) in enumerate(extras):
    items[v]=['Stores' if i<5 else 'Hardware',l,d,0,'C' if i in (0,4,5,6,7,8,11,12,13,14) else 'D',s]
def skin(v):
    if v.startswith(("PL-4T","KD-6T","HT-2","HH-3T")):return v
    if v in ('PL-5E_Blue','PL-12_Blue','Trial_Blue'):return 'Blue'
    if v=='Trial_Red':return 'Red'
    if v=='Bomb_250_Class':return 'Olive'
    if v in ('FYC1400','KZ900_Study','RocketPod_Study'):return 'Gray'
    return 'Pearl'
colors={'Blue':'40aecf','Red':'cc4636','Olive':'697154','Gray':'acb6bb','Pearl':'e0e0d9'}
def key(v):
    if v.startswith(("PL-4T","KD-6T","HT-2","HH-3T")):return v
    fam=items[v][0]
    if fam in ['Hardware','Stores']:return v
    if v.startswith('PL-5E'):fam='PL-5E'
    if v=='SD-10A':fam=v
    return fam+'_'+skin(v)
seams={'PL-2':[.096,.274,.36,.805,.954], 'PL-5':[.096,.355,.428,.673,.801,.966], 'PL-8':[.087,.176,.26,.342,.429,.46,.642,.68,.744,.83,.878,.907], 'PL-4':[.205,.336,.444,.65,.812,.955],'PL-11':[.223,.317,.425,.624,.788,.874,.959],'PL-12':[.225,.273,.364,.445,.526,.598,.774,.851,.947], 'Stores':[.182,.289,.53,.732,.833]}

