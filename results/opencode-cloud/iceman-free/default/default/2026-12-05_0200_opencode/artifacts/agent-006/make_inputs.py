from PIL import Image, ImageDraw
import os
base=r"C:\Программы\ai-model-tests\results\opencode-cloud\iceman-free\default\default\2026-12-05_0200_opencode\artifacts\agent-006\order\photos"
os.makedirs(base, exist_ok=True)

def save(name, size, bg, subject_offcenter=False, dark=False, label=""):
    img=Image.new('RGB', size, bg)
    d=ImageDraw.Draw(img)
    for i in range(0,size[0],40):
        d.line([(i,0),(i,size[1])], fill=(min(255,bg[0]+10),min(255,bg[1]+10),min(255,bg[2]+10)))
    sw,sh=size
    cx,cy = (int(sw*0.78), int(sh*0.45)) if subject_offcenter else (int(sw*0.5), int(sh*0.45))
    r=min(sw,sh)//6
    skin=(220,180,150) if not dark else (90,70,60)
    d.ellipse([cx-r,cy-r,cx+r,cy+r], fill=skin, outline=(50,40,30))
    d.rectangle([cx-r,cy+r, cx+r, cy+r+int(r*1.8)], fill=(80,120,160) if not dark else (30,45,60))
    d.rectangle([20,20,260,60], fill=(0,0,0))
    d.text((30,30), label, fill=(255,255,255))
    if dark:
        img = img.point(lambda p: int(p*0.35))
    img.save(os.path.join(base,name), quality=95, dpi=(300,300))

photos=[
 ("01_landscape_park.jpg",(1800,1200),(120,170,210),False,False,"landscape park"),
 ("02_portrait_person.jpg",(1200,1800),(140,160,130),False,False,"portrait centered"),
 ("03_landscape_face_offcenter.jpg",(1800,1200),(170,150,120),True,False,"face off-center"),
 ("04_portrait_dark.jpg",(1200,1800),(60,55,50),False,True,"dark underexposed"),
 ("05_landscape_group.jpg",(2000,1333),(100,140,100),False,False,"group"),
 ("06_portrait_lowres.jpg",(600,400),(150,130,110),False,False,"low res"),
 ("07_landscape_sunset.jpg",(1800,1200),(200,140,90),False,False,"sunset"),
 ("08_portrait_best.jpg",(1500,2100),(130,150,170),False,False,"best portrait"),
]
for p in photos: save(*p)

# invoice pdf
page = Image.new('RGB',(1240,1754),(255,255,255))
d=ImageDraw.Draw(page)
y=80
for line in ["INVOICE / СЧЕТ","Customer: Ivan Petrov","Date: 2026-12-05","","1. Photo printing 10x15 - 8 pcs - 800 RUB","2. Document print A4 - 1 pc - 20 RUB","","TOTAL: 820 RUB","","Thank you!"]:
    d.text((80,y), line, fill=(0,0,0)); y+=40
page.save(r"C:\Программы\ai-model-tests\results\opencode-cloud\iceman-free\default\default\2026-12-05_0200_opencode\artifacts\agent-006\order\invoice.pdf","PDF",resolution=150.0)

open(r"C:\Программы\ai-model-tests\results\opencode-cloud\iceman-free\default\default\2026-12-05_0200_opencode\artifacts\agent-006\order\notes.txt","w",encoding="utf-8").write(
"10x15 borderless photos, 4 per sheet, keep faces in frame, make the dark ones look normal, 2 copies of the best photo. The invoice on A4, 1 copy. Please check before printing and tell me the cost in sheets.")
print('ok')
