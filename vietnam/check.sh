# check.sh N: format, black/frozen/silent stretches, loudness, contact sheet, narration heard (all at once)
cd "$(dirname "$0")"; N=$1; V=out/$(grep -m1 "^NAME" story$N.py | cut -d"'" -f2)-tiktok.mp4
(ffprobe -v error -show_entries stream=codec_name,width,height,r_frame_rate,nb_frames,channels:format=duration,size -of compact $V) &
(ffmpeg -hide_banner -i $V -vf "scale=270:-1,blackdetect=d=.15:pix_th=.06,freezedetect=n=-60dB:d=1" -an -f null - 2>&1 | grep -E "black_start|freeze_start|rror"; echo black/freeze done) &
(ffmpeg -hide_banner -i $V -vn -af "silencedetect=noise=-45dB:duration=0.6,ebur128=peak=true" -f null - 2>&1 | grep -E "silence_start|^ +I: |^ +Peak: ") &
(ffmpeg -v error -y -i $V -vf "fps=1/1.6,scale=200:-1,tile=10x9" -frames:v 1 /root/fn/final$N.png) &
(/root/fn/venv/bin/python soundcheck.py $N 2>/dev/null | grep -v "^ *$") & wait
