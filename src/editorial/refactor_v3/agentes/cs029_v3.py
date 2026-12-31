from pathlib import Path
from PIL import Image
from collections import Counter
import numpy as np
for f in Path('source/source/build/CS029/frames').glob('*.png'):
 a=np.array(Image.open(f).convert('RGB'));bg=Counter(map(tuple,a[::4,::4].reshape(-1,3))).most_common(1)[0][0];a[(a==bg).all(axis=-1)]=(7,26,40);Image.fromarray(a).save(Path('CS029')/('CS029_'+f.stem[-2:]+'_v3.png'))
