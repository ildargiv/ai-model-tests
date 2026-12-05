# Commands — IMG_20261115_001324

1. import source_IMG_20261115_001324.dng (existing id 153)
2. photo.virtualCopy -> 159
3. develop.reset + mask.deleteAll
4. develop.wb mode=custom temp=3600 tint=-2
5. set_develop values: exposure=0.20 contrast=14 highlights=-50 shadows=40 whites=-10 blacks=-12 vibrance=12 saturation=0 texture=8 clarity=6 dehaze=3 sharpenAmount=40 sharpenRadius=1.0 sharpenDetail=25 sharpenMasking=50 nrLuminance=12 nrColor=20
6. mask.add linear start=(0.5,0.0) end=(0.5,0.5) name="Sky/top balance"
7. mask.adjust id=1 exposure=-0.20 highlights=-15 dehaze=6 saturation=-4
8. mask.add radial center=(0.5,0.55) rx=0.30 ry=0.30 angle=0 feather=70 invert=false name="Subject pop"
9. mask.adjust id=2 exposure=0.18 clarity=8 texture=6 saturation=3
10. export jpeg longEdge=2400 quality=92 sRGB metadata=none -> export.jpg
