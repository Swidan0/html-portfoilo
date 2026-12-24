"""Part 4, clear version: the shots in time order."""
from scenes4 import *
import clear as cl_
from scenes2 import CUE
D2 = cl_.low(D2, -2400)  # the name tag says it
SHOTS = [(1, '', Men19), (2, '', General), (3, '', A1), (3, 'Families', A2), (3, 'Many soldiers', A3), (4, '', B1), (4, 'Their guns', B2), (5, '', C1), (5, 'More than', C2), (6, '', D1), (6, 'The battle', D2), (7, '', E1), (7, 'Street', E2), (7, 'House', E3), (7, 'Most of', E4), (8, '', Out), (8, 'Tens of', F1),
    (9, '', G1), (9, 'And they', G2), (9, 'if we', G3), (10, '', H1), (10, 'He says', H2), (11, '', I1), (11, 'The attack', I2), (11, 'But it changed', I3)]
CUTS = {D1: 'blow a', B1: 'dressed as', B2: 'hidden in', C1: 'they attack', Men19: 'night changed', I2: 'failed', H2: 'Nobody is'}; CUES = {}
