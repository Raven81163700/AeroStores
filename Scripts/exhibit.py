"""Fictional static display pieces. All identifiers and catalogue values are invented."""
from catalog import *
spec={
'PL-4T':(3.54,.366,322,'霹雳四号特型','特殊空空武器','历史改型型','C01','e2e2d9','米白长罩、朱红窄环、宽弦中翼与分离的小尾翼。'),
'KD-6T':(5.44,.584,1290,'空地六号特型','核对地导弹','原创架空型','C02','cbd2d1','墨绿头罩接浅灰弹身，双侧后掠翼、单垂尾与低置平尾。'),
'HT-2':(3.18,.776,860,'航特二号','核航空炸弹','原创架空型','C03','626849','橄榄绿钝圆壳，浅黄批号，四片压筋尾板外覆环箍。'),
'HH-3T':(2.74,.296,208,'航火三号特型','核火箭弹','原创架空型','C04','a2b7bc','灰蓝长筒、浅灰肩套、红色端帽和带压筋的短尾翼。'),
'PL-4T_Blue':(3.54,.366,322,'霹雳四号特型 · 教练色','特殊空空武器','历史改型型','C05','48aaca','沿用特型造型，改涂天蓝色，保留红色小帽，两侧使用小号数字。')}
letters=dict(zip(spec,'AGBRA'))
def register():
    for v,(l,d,m,name,cat,kind,ref,c,note) in spec.items():
        items[v]=[v.split('_')[0],l,d,0,kind,ref]
register()
