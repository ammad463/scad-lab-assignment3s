# Assignment 3 spikes (Q3 booking, Q4 order status)
Setup: `pip install -r requirements.txt` (Python 3.10+). On Windows use Git Bash, or run the two commands inside run.sh by hand.

Headless run (writes CSV and HTML reports to <folder>/results):

    bash run.sh q3 /v1/bookings 100    # also /v2/bookings, and 200 users
    bash run.sh q4 poll 50             # also sse; 50, 100, 200 users

With the Locust web page (for screenshots):

    cd q3
    uvicorn app:app --port 8000                  # terminal 1
    VARIANT=/v1/bookings locust -H http://127.0.0.1:8000   # terminal 2, open http://localhost:8089

Restart uvicorn between runs so the Q3 queue starts empty.
"Tests" here are the Locust load tests; results/ holds the reference run.
