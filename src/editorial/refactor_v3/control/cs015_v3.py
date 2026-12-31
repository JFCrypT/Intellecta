from PIL import Image
import numpy as np
from pathlib import Path
from collections import Counter
for f in sorted(Path('source/original_sources/flat').glob('CS015_*.png')):
 a=np.array(Image.open(f).convert('RGB'));bg=Counter(map(tuple,a[::4,::4].reshape(-1,3))).most_common(1)[0][0]
 a[(a==bg).all(axis=-1)]=(7,26,40)
 Image.fromarray(a).save(Path('CS015')/(f.stem+'_v3.png'))
