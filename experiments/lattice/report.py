from reportlab.pdfgen import canvas
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.pdfbase import pdfmetrics
from reportlab.lib.utils import simpleSplit
from reportlab.lib.colors import HexColor
import pandas as pd,numpy as np
for name,f in [('R','Sans'),('B','Sans-Bold'),('S','Serif')]:
    pdfmetrics.registerFont(TTFont(name,'/usr/share/fonts/truetype/dejavu/DejaVu'+f+'.ttf'))
c=canvas.Canvas('Symmetry-in-Three-Dimensions.pdf',pagesize=(612,792))
c.setTitle('When does a grid look relativistic?')
ink='#142d3e';teal='#00756c';gray='#4b6171';orange='#b74c25';blue='#315bb1'
def text(x,y,s,sz=10,font='R',color=ink,right=False):
    c.setFont(font,sz);c.setFillColor(HexColor(color))
    assert pdfmetrics.stringWidth(s,font,sz)<(x-35 if right else 578-x),s
    (c.drawRightString if right else c.drawString)(x,792-y,s)
def line(x,y,r,b,color='#d6e1e3',lw=.65):
    c.setLineWidth(lw);c.setStrokeColor(HexColor(color));c.line(x,792-y,r,792-b)
def para(y,s,sz=10.6,color=ink):
    for a in simpleSplit(s,'R',sz,512):
        text(49,y,a,sz,'R',color);y+=sz*1.48
    return y
def head(i,lab,title):
    if i>1:c.showPage()
    text(49,43,'RECURRENCE STUDY     /     '+lab.upper(),9,'B',teal)
    text(563,43,'25 DEC 2026',9,'B',gray,True)
    line(49,57,563,57,teal,1.2);text(49,99,title,23,'S')
    line(49,744,563,744);text(49,763,'COMPUTATIONAL RESEARCH NOTE     /     SCOTT SUNDY’S ROTOR MODEL',8,'B',gray)
    text(563,763,str(i)+'   /   4',9,'B',teal,True)
def sub(y,s):text(49,y,s,13,'B',teal)
def table(y,rows,cols,h=26):
    for i,row in enumerate(rows):
        if i%2==0:
            c.setFillColor(HexColor('#e9f3f2' if i==0 else '#f3f6f7'));c.rect(48,792-y-h,516,h,fill=1,stroke=0)
        for j,(v,x) in enumerate(zip(row,cols)):
            text(x,y+h*.65,v,9.0 if not i else 9.6,'B' if not i or not j else 'R',teal if not i else ink,j>0)
        y+=h
    return y
head(1,'Findings','When does a grid look relativistic?')
para(131,'A grid can look nearly identical in every direction and still reveal motion relative to it. In this model, improving the symmetry of space alone barely changed the error between moving frames.',12)
sub(212,'How the moving-frame error changes with scale')
para(235,'Each point is the largest fractional frequency mismatch after a Lorentz transformation of a simulated wave. Both axes use logarithmic spacing. Lower is better.',10,gray)
data=pd.read_csv('waves.csv')
data=data[(data.q==4)&(data.speed_fraction==.6)]
xx=lambda k:108+71*np.log2(k/16)
yy=lambda e:290-20*np.log10(e)
for e in [0,-2,-4,-6,-8,-10,-12]:
    line(106,yy(10**e),536,yy(10**e));text(97,yy(10**e)+3,'1' if not e else '10^'+str(e),9,'R',gray,True)
for k in [16,32,64,128,256,512,1024]:text(xx(k)-8,549,str(k),9)
for i,(r,label,col) in enumerate([('biased','Biased axis',orange),('axis','Nearest neighbors',ink),('space4','Spatial correction',blue),('both4','Space + time',teal)]):
    pts=[(xx(a.L),yy(a.max_boost_residual)) for a in data[data.rule==r].itertuples()]
    for a,b in zip(pts,pts[1:]):line(*a,*b,col,1.8)
    for a,b in pts:
        c.setFillColor(HexColor(col));c.circle(a,792-b,2.6,fill=1,stroke=0)
    u=[50,158,304,448][i];line(u,576,u+13,576,col,2);text(u+18,579,label,8.7,'B',col)
para(608,'Horizontal axis L measures how finely the structure spans the grid. The test holds scaled wave number at 4 and uses a frame speed of 60% of the continuum wave speed. The grid remains detectable to probes that resolve individual sites.',9.4,gray)
sub(668,'What the result establishes')
para(690,'The inverse-square pattern depends on the update rule. Matched corrections to space and time gave inverse-fourth-power behavior for weak waves. These results do not establish a discrete physical universe.',10)
head(2,'Frame tests','Direction and motion are different tests')
para(130,'The direction test rotates a wave without changing its wavelength. The frame test changes both frequency and wave vector, then asks whether that pair is still allowed by the same lattice rule.')
sub(203,'Errors in parts per million at L = 32, q = 4 and β = 0.6')
table(220,[['Interaction rule','Direction spread','Frame mismatch'],['6 nearest neighbors','365.51','2,087.43'],['18 neighbors','0.143','2,087.66'],['26 neighbors','0.169','2,087.66'],['Spatial correction','1.014','409.00'],['Space and time correction','1.014','23.45'],['10% stronger z links','41,239.31','97,827.97']],[57,405,554])
para(430,'Here q is scaled wave number and β is frame speed divided by c. The 18-neighbor rule reduced directional spread about 2,560-fold. Its worst moving-frame discrepancy was essentially unchanged.',10,gray)
sub(501,'A shared speed matters')
para(526,'Two coupled scalar fields with the same characteristic speed gave a worst mismatch of about 2.1 parts per million at L = 1,024. Raising one speed by 1% left a mismatch of 1.57% in one branch under the same reference transformation.')
sub(613,'How the comparison was checked')
para(637,'Six update rules were tested on 4,101 directions, three wavelengths in scaled units, three speeds and three boost axes. A separate real-space calculation on a 40 × 40 × 40 periodic grid matched discrete Fourier evolution to within 10⁻¹⁴ in relative field norm. This validates the numerical implementation of the weak-wave rules.')
head(3,'Moving clocks','A moving wall can reveal the grid')
para(130,'A wall is a localized twist in the rotor angles. Its width oscillates, which gives us a clock. We started each wall at rest, pushed it, then measured the width and vibration after the push ended. No clock correction was programmed into the launch.')
sub(219,'Direct three-dimensional runs at L = 16')
rows=[['Normal to wall','Speed / c','Width','Clock rate','Relativity']]
for a in pd.read_csv('slab4_summary.csv').itertuples():
    if a.drive: rows.append([['Grid axis','Face diagonal','Cube diagonal'][a.d-1]]+[f'{100*b:.3f}%' for b in (a.beta,a.width_measured,a.clock_measured,a.target)])
table(235,rows,[57,277,357,459,554],29)
para(378,'Width and clock rate are percentages of their respective resting values. The last column gives the prediction for both at each measured speed. These runs use a 4 × 4 transverse section with a long third dimension.',9.7,gray)
sub(452,'Why the diagonal looks closer')
para(477,'The nearest-neighbor rule transfers a disturbance only through the six adjacent sites. Its first correction depends on the direction of travel. In these runs the clock fell short of the predicted rate by 0.508 percentage points along an axis and 0.154 along the cube diagonal.')
sub(581,'Does the inverse-square trend survive?')
para(606,'Yes for the selected wall tests. Five link rules across three orientations gave fitted powers between 1.99 and 2.01 for both mixed-frequency asymmetry and clock disagreement. The fit covers L = 128 to 1,024. The sign and size of the mismatch depended on the rule. We did not apply the combined weak-wave correction to the nonlinear wall.')
head(4,'Interpretation','What it takes to hide a grid')
para(133,'For this class of scalar rules, three conditions explain why a relativistic approximation can work at long wavelengths. They are not a proof of the minimum requirements for every possible theory.',11)
for y,label,body in [
(213,'01    Balance the directions','Equal leading spatial couplings give the same wave speed along every axis. A 10% bias in the z links left a roughly 9.9% frame mismatch even at L = 1,024 in the selected test.'),
(309,'02    Match the speed across fields','Clocks, signals and the forces holding matter together would all have to agree on one speed. Even two individually isotropic fields can fail that test.'),
(402,'03    Check space and time together','Higher-order spatial terms can expose orientation. The discrete time update introduces its own correction. Cancelling both changed the leading error from about 1/L² to 1/L⁴ in the weak-wave calculation.')]:
    sub(y,label);para(y+23,body,10.3)
line(49,506,563,506)
sub(537,'What remains unresolved')
para(561,'A probe whose wavelength stays fixed in grid units still saw a 0.51% worst frequency error with the combined correction at L = 1,024. The worst boost error across the full sweep was 1.75 parts per billion for that rule at L = 1,024. These scalar simulations do not derive electromagnetism, gravity, quantum mechanics, or eternal recurrence.',10.3)
para(657,'The companion archive contains equations, reproducible tests, raw traces and references. Relevant prior work includes Thampi et al. (arXiv:1202.3299), lattice improvement (hep-lat/9611010), and the discrete double sine-Gordon model (Phys. Rev. E 51, 4958).',9.5,gray)
c.save()
