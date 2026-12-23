# Chalk & Chaos · Vietnam — Episode 5: (narration, headline, speed)
LINES = [
 ('When is your birthday? In nineteen sixty nine, the answer could send you to war.', 'YOUR BIRTHDAY', 1.0),
 ('Here is how it works. Three hundred sixty six blue capsules. A birthday in every one. And one hand, in one jar, live on television.', 'THE LOTTERY', 1.05),
 ("First one out: September fourteenth. If that's you, | start packing. Last one out: June eighth. If that's you, | breathe.", 'FIRST AND LAST', 1.02),
 ("Unless your family has money. Then there is college. Or a doctor, with a very helpful pen. And if you're poor? There is the bus.", 'WAYS OUT', 1.05),
 ('But one man did not hide, and did not run. The heavyweight champion of the world, Muhammad Ali, just said: | no. | So they took his title.', 'THE CHAMP', 1.03),
 ('Soon, everybody was saying it. Two million people, in one day. Even soldiers, who had just come home.', 'OCTOBER 15', 1.05),
 ('Then the war came to a school. May fourth, nineteen seventy. Kent State, Ohio. Soldiers on one side. Students on the other.', 'KENT STATE', 0.98),
 ('Thirteen seconds. Sixty seven shots. | Four students were killed. Two of them were just walking to class.', '', 0.93),
 ('After that, millions of students went on strike. Hundreds of schools shut down. And at dinner tables, fathers and sons stopped talking.', 'STRIKE', 1.03),
 ('So America went home. | But the war did not. And the people who had trusted America, were still in Saigon. Part six: the last helicopter.', '1973', 1.0),
]
END = "Follow Chalk and Chaos, so you don't miss the ending."
GAP = .2; LEAD = .22
NAME = 'vietnam-part5'; PART = 'VIETNAM · PART 5'; NEXT = ("PART 6", "THE LAST HELICOPTER")
TH = [[(0, 1.5, 65), (1.5, 0.5, 64), (2, 1, 62), (3, 1, 65)], [(0, 1, 67), (1, 3, 64)], [(0, 1.5, 69), (1.5, 0.5, 67), (2, 1, 65), (3, 1, 64)], [(0, 1, 61), (1, 1, 64), (2, 2, 57)]]; KEY = 2
COVER = (0, 3., ['BORN ON', 'THE WRONG DAY'], 'AMERICA · 1969')
NUM = (('nineteen sixty nine', '1969'), ('Three hundred sixty six', '366'), ('September fourteenth', 'September 14'), ('June eighth', 'June 8'), ('Two million', '2 million'), ('May fourth, nineteen seventy', 'May 4, 1970'), ('Thirteen seconds', '13 seconds'), ('Sixty seven', '67'))
SCORE = [('clock', 0), ('clock', 0), ('clock', 0), ('folk', 0), ('rock', 0), ('rock', 0), ('doubt', 0), ('hush', 0), ('folk', 0), ('elegy', 0), ('end', 0)]
HUD = [(2, 'Three hundred', 'BIRTHDAYS', '366'), (3, '', 'CALLED UP', '1ST', '#ff6a4a'), (3, 'Last one', 'CALLED UP', '366TH'), (4, '', 'WAY OUT', 'COLLEGE'), (4, 'Or a doctor', 'WAY OUT', 'A NOTE'), (4, "And if you're", 'WAY OUT', 'NONE', '#ff6a4a'), (5, '', None), (6, 'Two million', 'MARCHING', (0, 2, .1, ' MILLION')), (7, '', None)]
BEATS = [(1, 'could send', 'shake'), (2, 'one hand', 'punch'), (3, 'First one', 'shake'), (3, 'start packing', 'punch'), (3, 'breathe', 'punch'), (4, 'the bus', 'punch'), (5, 'no.', 'slam', 'NO.', 700), (5, 'took his', 'shake'), (6, 'Two million', 'shake'), (7, 'Kent State', 'punch'), (9, 'shut down', 'shake'), (10, 'did not', 'shake')]
CALM = ('F1', 'G1', 'G2', 'G3', 'H3', 'I3', 'Trust')
HUSH = [(1, 'could send', .35), (3, 'breathe', .35), (5, 'no.', .5), (8, 'Four students', .6), (10, 'But the war', .5)]
