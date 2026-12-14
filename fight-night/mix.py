# usage: mix.py ep -> out/<name>.mp4 (frames + narration + sfx + ducked music)
import json, subprocess, sys
ep = sys.argv[1]; P = json.load(open(f'pages/{ep}.json')); T = P['total']; ins, f = [], ''
for i, (p, t) in enumerate(P['audio']): ins += ['-i', p]; f += f'[{i+1}:a]aresample=44100,adelay={int(t*1000)}:all=1[v{i}];'
nv = len(P['audio']); f += ''.join(f'[v{i}]' for i in range(nv)) + f'amix=inputs={nv}:normalize=0,apad=whole_dur={T},asplit=2[voice][key];'
for j, (p, t) in enumerate(P['sfx']): ins += ['-i', p]; f += f'[{nv+j+1}:a]aresample=44100,adelay={int(t*1000)}:all=1,volume=0.45[s{j}];'
ns = len(P['sfx']); f += ''.join(f'[s{j}]' for j in range(ns)) + f'amix=inputs={ns}:normalize=0,apad=whole_dur={T}[fx];'
ins += ['-stream_loop', '-1', '-i', 'music.wav']; mi = nv + ns + 1
f += f'[{mi}:a]aresample=44100,atrim=0:{T},volume=0.6,afade=t=in:d=0.5,afade=t=out:st={T-1.5}:d=1.5[mraw];[mraw][key]sidechaincompress=threshold=0.03:ratio=8:attack=20:release=350[mus];[voice][fx][mus]amix=inputs=3:normalize=0,alimiter=limit=0.93[a]'
out = f'out/{P["name"]}.mp4'
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-framerate', '30', '-i', f'/root/fn/frames_{ep}/%04d.jpg', *ins, '-filter_complex', f, '-map', '0:v', '-map', '[a]', '-t', str(T),
                '-c:v', 'libx264', '-pix_fmt', 'yuv420p', '-crf', '21', '-preset', 'medium', '-c:a', 'aac', '-b:a', '192k', '-movflags', '+faststart', out], check=True); print(out)
