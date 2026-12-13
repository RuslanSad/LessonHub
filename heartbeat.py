import signal
import time


def handle_stop(signum, frame):
    global running
    running = False


running = True
signal.signal(signal.SIGTERM, handle_stop)
INTERVAL_SECONDS = 2

while running:
    print("LessonHub is alive")
    time.sleep(INTERVAL_SECONDS)
with open("/home/ruslan/lessonhub/heartbeat.log", "a", encoding="utf-8") as log:
    log.write("LessonHub stopped\n")
