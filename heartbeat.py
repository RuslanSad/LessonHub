import time , signal

def handle_stop(signum, frame):
    global running
    running = False

running = True
signal.signal(signal.SIGTERM , handle_stop)

while running :
    print('LessonHub is alive')
    time.sleep(5)
with open('/home/ruslan/lessonhub/heartbeat.log','a',encoding='utf-8') as log:
    log.write('LessonHub stopped\n')
