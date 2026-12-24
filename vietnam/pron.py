# how the narrator says the hard names
P = {'Dien Bien Phu': 'djˌɛn bjˌɛn fˈu', 'Ho Chi Minh': 'hˌO ʧˌi mˈɪn', 'Cu Chi': 'kˌu ʧˈi', 'Hue': 'hwˈA', 'Tonkin': 'tˈɑnkɪn', 'Maddox': 'mˈædəks', 'Cronkite': 'kɹˈɑnkˌIt', 'Da Nang': 'dˌɑ nˈæŋ', 'Tet': 'tˈɛt', 'Saigon': 'sˌIɡˈɑn', 'Kyiv': 'kˈiv', 'Auschwitz': 'ˈWʃvˌɪts'}
def say(t):
    import re
    for k, v in P.items(): t = re.sub(r'\b' + k + r'\b', f'[{k}](/{v}/)', t)
    return t
