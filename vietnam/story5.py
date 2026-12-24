# Chalk & Chaos · Vietnam — Episode 5: (narration, headline, speed)
LINES = [
 ('When is your birthday? In nineteen sixty nine, the answer could send you to war.', 'YOUR BIRTHDAY', 1.0),
 ('But first, rewind two years. The heavyweight champion of the world, Muhammad Ali, gets called to the army. They call his name. | He does not move. They call it again. | No. | So they take his title.', 'APRIL 28, 1967', 1.06),
 ('Two years later, everybody is saying it. Two million people, in one day. Even soldiers, who had just come home.', 'OCTOBER 15, 1969', 1.05),
 ('Six weeks after that, America holds a lottery. | You do not want to win. Three hundred sixty six blue capsules. A birthday in every one. And one hand, in one jar, live on television.', 'DECEMBER 1, 1969', 1.06),
 ("First one out: September fourteenth. If that's you, | start packing. Last one out: June eighth. If that's you, | breathe.", 'FIRST AND LAST', 1.03),
 ("Unless your family has money. Then there is college. Or a doctor, with a very helpful pen. And if you're poor? There is the bus.", 'WAYS OUT', 1.06),
 ('Now, nineteen seventy. The president had promised to end the war. | He made it bigger. On May fourth, at Kent State, Ohio: soldiers on one side. Students on the other.', 'APRIL 30, 1970', 1.0),
 ('Thirteen seconds. Sixty seven shots. | Four students were killed. Two of them were just walking to class.', '', 0.93),
 ('After that, millions of students went on strike. Hundreds of schools shut down. And at dinner tables, fathers and sons stopped talking.', 'STRIKE', 1.05),
 ('So America went home. | But the war did not. And the people who had trusted America, were still in Saigon. Part six: the last helicopter.', '1973', 1.0),
]
END = 'Follow Chalk and Chaos. The last seat is leaving.'
GAP = .2; LEAD = .22
NAME = 'vietnam-part5'; PART = 'VIETNAM · PART 5'; NEXT = ("PART 6", "THE LAST HELICOPTER")
TH = [[(0, 1.5, 65), (1.5, 0.5, 64), (2, 1, 62), (3, 1, 65)], [(0, 1, 67), (1, 3, 64)], [(0, 1.5, 69), (1.5, 0.5, 67), (2, 1, 65), (3, 1, 64)], [(0, 1, 61), (1, 1, 64), (2, 2, 57)]]; KEY = 2
COVER = (0, 3., ['BORN ON', 'THE WRONG DAY'], 'AMERICA · 1969')
NUM = (('nineteen sixty nine', '1969'), ('Three hundred sixty six', '366'), ('September fourteenth', 'September 14'), ('June eighth', 'June 8'), ('Two million', '2 million'), ('nineteen seventy', '1970'), ('May fourth', 'May 4'), ('Thirteen seconds', '13 seconds'), ('Sixty seven', '67'))
SCORE = [('clock', 0), ('rock', 0), ('rock', 0), ('clock', 0), ('clock', 0), ('folk', 0), ('doubt', 0), ('hush', 0), ('folk', 0), ('elegy', 0), ('end', 0)]
HUD = [(2, 'The heavyweight', 'UNDEFEATED', '29-0'), (2, 'So they', 'TITLES', '0', '#ff6a4a'), (3, 'Two million', 'MARCHING', (0, 2, .1, ' MILLION')), (3, '', None), (4, '', None), (4, 'Three hundred', 'BIRTHDAYS', '366'), (5, '', 'CALLED UP', '1ST', '#ff6a4a'), (5, 'Last one', 'CALLED UP', '366TH'), (6, '', 'WAY OUT', 'COLLEGE'), (6, 'Or a doctor', 'WAY OUT', 'A NOTE'), (6, "And if you're", 'WAY OUT', 'NONE', '#ff6a4a'), (7, '', None)]
BEATS = [(1, 'could send', 'shake'), (2, 'He does not', 'punch'), (2, 'No.', 'slam', 'NO.', 440), (2, 'take his', 'shake'), (3, 'Two million', 'shake'), (4, 'not want', 'punch'), (4, 'one hand', 'punch'), (5, 'First one', 'shake'), (5, 'start packing', 'punch'), (5, 'breathe', 'punch'), (6, 'the bus', 'punch'), (7, 'He made', 'shake'), (9, 'shut down', 'shake'), (10, 'did not', 'shake')]
CALM = ('F1', 'G1', 'G2', 'G3', 'H3', 'I3', 'Keep')
HUSH = [(1, 'could send', .35), (2, 'He does not', .38), (2, 'No.', .4), (4, 'You do not', .38), (5, 'breathe', .35), (7, 'He made', .38), (8, 'Four students', .6), (10, 'But the war', .5)]
PEAK = .66
