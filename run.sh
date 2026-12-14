# usage: bash run.sh q3 /v1/bookings 100   |   bash run.sh q4 sse 200
cd "$(dirname "$0")/$1"; mkdir -p results
TAG="$(echo $2 | tr -d / )_$3"
uvicorn app:app --port 8000 --log-level warning --timeout-graceful-shutdown 2 & S=$!
sleep 2
VARIANT=$2 locust -f locustfile.py --headless -u $3 -r 20 -t ${T:-60s} --host http://127.0.0.1:8000 \
  --csv results/$TAG --html results/$TAG.html --only-summary --stop-timeout 1 >/dev/null 2>&1
[ "$1" = q3 ] && curl -s http://127.0.0.1:8000/stats | tee results/$TAG.stats.json
kill $S; wait $S 2>/dev/null; echo
