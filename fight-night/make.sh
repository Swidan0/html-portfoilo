# usage: bash make.sh ep [ep...]  (run from fight-night/)  build -> render -> mix -> delete frames
for ep in "$@"; do
  curl -sf -o /dev/null http://127.0.0.1:8765/engine.js || { (nohup python3 -m http.server 8765 >/dev/null 2>&1 &); sleep 2; }
  python3 build.py $ep && node render.js $ep test 3,20 && node render.js $ep && /root/fn/venv/bin/python mix.py $ep && rm -rf /root/fn/frames_$ep && echo "DONE $ep" || echo "FAILED $ep"
done
