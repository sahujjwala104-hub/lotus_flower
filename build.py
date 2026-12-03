from PIL import Image, ImageChops, ImageEnhance
from pathlib import Path
import sys
root=Path(__file__).parent
src=Image.open(sys.argv[1] if len(sys.argv)>1 else root/'reference.webp').convert('RGB')
W,H=900,1350
out=Image.new('RGB',(W,H))
# Preserve the original flower texture; black pixels disappear under screen blending.
for x,y,s,angle in [(25,30,560,12),(350,310,535,-13),(45,650,610,7)]:
    tile=src.resize((s,s),Image.Resampling.LANCZOS).rotate(angle,Image.Resampling.BICUBIC,expand=True,fillcolor=(0,0,0))
    layer=Image.new('RGB',(W,H));layer.paste(tile,(x,y));out=ImageChops.screen(out,layer)
out.save(root/'bouquet.webp',quality=96)
out.save(root/'preview.jpg',quality=95)
