from pathlib import Path
import json
from visual import make_card
S=json.loads((Path(__file__).parent/'storyboard.json').read_text())
def frame(i):return make_card('CS033',i,len(S['cards']),*S['cards'][i-1],'RAG Y RECUPERACIÓN')
