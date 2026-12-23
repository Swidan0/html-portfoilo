import sys; from PIL import Image
f = sys.argv[2:]; k = 5; r = -(-len(f) // k); s = Image.new('RGB', (400 * k, 711 * r))
for i, x in enumerate(f): s.paste(Image.open(x).convert('RGB').resize((400, 711)), (i % k * 400, i // k * 711))
s.save(sys.argv[1])
