# LessonHub

`heartbeat.py` — учебный скрипт для проверки работы процесса. Каждые 2 секунды он выводит `LessonHub is alive`. При получении сигнала `SIGTERM` скрипт завершает цикл и дописывает `LessonHub stopped` в файл `heartbeat.log`.

## Как запустить?

```bash
python3 heartbeat.py
```

Для остановки нажмите `Ctrl+C`.

Проект используется для практики Linux и Git.
