from PIL import Image
import numpy as np
from pathlib import Path
from collections import Counter
for f in Path('source/source/build/CS030/frames').glob('*.png'):
 a=np.array(Image.open(f).convert('RGB'));bg=Counter(map(tuple,a[::4,::4].reshape(-1,3))).most_common(1)[0][0];a[(a==bg).all(axis=-1)]=(7,26,40);Image.fromarray(a).save(Path('CS030')/('CS030_'+f.stem[-2:]+'_v3.png'))
