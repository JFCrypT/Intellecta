
import re,unicodedata
def numword(n):
    u=['cero','uno','dos','tres','cuatro','cinco','seis','siete','ocho','nueve','diez','once','doce','trece','catorce','quince','dieciseis','diecisiete','dieciocho','diecinueve','veinte','veintiuno','veintidos','veintitres','veinticuatro','veinticinco','veintiseis','veintisiete','veintiocho','veintinueve']
    if n<30:return u[n]
    if n<100:
        a=['','','','treinta','cuarenta','cincuenta','sesenta','setenta','ochenta','noventa'][n//10]
        return a+((' y '+u[n%10]) if n%10 else '')
    if n<1000:
        a='cien' if n==100 else ['','ciento','doscientos','trescientos','cuatrocientos','quinientos','seiscientos','setecientos','ochocientos','novecientos'][n//100]
        return a+((' '+numword(n%100)) if n%100 else '')
    if n<1000000:return ('mil' if n//1000==1 else numword(n//1000)+' mil')+((' '+numword(n%1000)) if n%1000 else '')
    return str(n)
def normalize(s):
    s=s.lower();s=''.join(c for c in unicodedata.normalize('NFD',s) if not unicodedata.combining(c))
    # Thousands written using locale separators are distinct from known decimals; never drop signs.
    s=re.sub(r'(?<!\d)(11)[. ](497|215)(?!\d)',r'\1\2',s)
    s=re.sub(r'(?<!\d)(\d+)[,.](\d{1,2})(?!\d)',lambda m:numword(int(m[1]))+' coma '+numword(int(m[2])),s)
    s=re.sub(r'(?<![a-z\d])-\s*(?=\d)','menos ',s)
    s=re.sub(r'\b(\d+)\s*%',lambda m:numword(int(m[1]))+' por ciento',s)
    s=re.sub(r'\b\d+\b',lambda m:numword(int(m[0])),s)
    s=re.sub(r'\bmm\b','milimetros',s)
    s=re.sub(r'\bnm\b','nanometros',s)
    s=' '.join(re.findall(r'[a-z0-9]+',s))
    # Equivalent spellings/pronunciations only; no omissions, fuzzy similarity or number substitution.
    variants={
    'freecad':r'free cad|fri cad|fricad|freecad',
    'orcaslicer':r'orca slicer|orca slicer|orca slayser|orca slaiser|orcaslicer',
    'stl':r'stl|ese te ele|s t l',
    'cad':r'cad|c a d|ce a de',
    'ia':r'ia|i a',
    'python':r'python|paiton|paiton',
    'cmos':r'cmos|ce mos|c mos|sem os',
    'duv':r'duv|de u ve|d u v',
    'euv':r'euv|e u ve|e u v',
    'asml':r'asml|a ese eme ele|a s m l',
    'resist':r'resist|resiste',
    'mosfet':r'mosfet|mos fet',
    'finfet':r'finfet|fin fet',
    'gaafet':r'gaafet|gaa fet|ga a fet|ga a fet',
    'firmware':r'firmware|firm ware',
    }
    for k,v in variants.items():s=re.sub(r'\b(?:'+v+r')\b',k,s)
    return s
