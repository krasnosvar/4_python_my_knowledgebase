# docker-compose, volumes, networks

## Зачем compose

`docker-compose` (сейчас - плагин `docker compose`, без дефиса) описывает
**несколько контейнеров как единую систему** для локальной разработки: само
приложение, база данных, кэш и т.д., одной командой:

```bash
docker compose up            # поднять сервисы (сборка при необходимости)
docker compose up -d         # запуск в фоне
docker compose up --build    # принудительно пересобрать образы перед запуском
docker compose down          # остановить и удалить контейнеры и сети
docker compose down -v       # остановить сервисы и удалить named volumes

docker compose ps            # статус сервисов
docker compose logs -f app   # потоковые логи сервиса app
docker compose exec app sh   # зайти в контейнер сервиса
```

## Минимальный docker-compose.yml

```yaml
services:
  app:
    build: .
    ports:
      - "8000:8000"
    environment:
      - DATABASE_URL=postgresql://user:pass@db:5432/appdb
    depends_on:
      - db

  db:
    image: postgres:16-alpine
    environment:
      - POSTGRES_USER=user
      - POSTGRES_PASSWORD=pass
      - POSTGRES_DB=appdb
    volumes:
      - pgdata:/var/lib/postgresql/data

volumes:
  pgdata:
```

## Сети: сервисы видят друг друга по имени

⚠️ Ключевая деталь: compose автоматически создаёт **общую сеть** для всех
сервисов проекта, и внутри неё сервисы обращаются друг к другу **по имени
сервиса как по hostname**, а не по `localhost`. В примере выше `app`
подключается к базе по адресу `db:5432` - `db` тут не placeholder, а
буквально имя сервиса из `docker-compose.yml`, которое резолвится
встроенным DNS Docker.

`depends_on` контролирует только **порядок запуска контейнера**, а не
готовность приложения внутри него (Postgres может ещё не принимать
подключения, пока контейнер уже "запущен"). Для настоящего ожидания
готовности используют `healthcheck` + `condition: service_healthy` в
`depends_on`, либо retry-логику на стороне клиента приложения.

## Volumes: именованные vs bind mount

| Тип | Синтаксис | Где хранится | Когда использовать |
| :--- | :--- | :--- | :--- |
| **Named volume** | `pgdata:/var/lib/postgresql/data` | Управляется Docker (обычно `/var/lib/docker/volumes/...`) | Персистентные данные сервисов (БД, кэши), переживают `docker compose down` (без `-v`) |
| **Bind mount** | `./app:/app` | Обычная папка на хосте, путь вы указываете сами | Локальная разработка: правки кода на хосте сразу видны в контейнере без пересборки образа |
| **Anonymous volume** | `/var/lib/postgresql/data` (без имени слева) | Управляется Docker, но без явного имени | Обычно избегают: сложно переиспользовать между запусками, легко случайно расплодить мусорные volume'ы |

Типичный паттерн для разработки - совместить оба: bind mount кода для
горячей перезагрузки + named volume для данных БД:

```yaml
services:
  app:
    build: .
    volumes:
      - ./app:/app          # bind mount: код с хоста виден в контейнере
    ports:
      - "8000:8000"
  db:
    image: postgres:16-alpine
    volumes:
      - pgdata:/var/lib/postgresql/data   # named volume: данные БД
volumes:
  pgdata:
```

## EXPOSE / ports - ещё раз про публикацию портов

`EXPOSE` в Dockerfile - просто документация. Реальная публикация порта наружу
(на хост) задаётся только в `docker run -p host:container` или в
`ports: ["host:container"]` в compose. Без этого сервис доступен **только**
другим контейнерам той же сети - что часто и является желаемым поведением
для внутренних сервисов вроде базы данных, которую наружу открывать не нужно.

## Проверить понимание

1. Как сервис `app` в `docker-compose.yml` может отправлять запросы в базу
данных `db`, объявленную в том же файле? Нужно ли открывать порт наружу
через `ports` в блоке `db`?

<details>
<summary>Разбор</summary>

Docker Compose автоматически создаёт для всех сервисов проекта общую сеть и
включает внутренний DNS. Сервис `app` может обращаться к базе напрямую по
имени сервиса как по сетевому хосту: `db:5432`. Пробрасывать порт на хост через
директиву `ports` в блоке `db` не нужно: внутри изолированной сети сервисы
видят порты друг друга напрямую, а отсутствие `ports` дополнительно защищает
базу от прямого доступа с хост-машины.

</details>

2. Чем принципиально отличается удаление сервисов через `docker compose down`
от `docker compose down -v`?

<details>
<summary>Разбор</summary>

Команда `docker compose down` останавливает и удаляет контейнеры и общую сеть,
но оставляет нетронутыми именованные тома (named volumes). Данные в них (база
данных, загруженные файлы) сохраняются и будут доступны при следующем `up`.
Команда `docker compose down -v` дополнительно удаляет все объявленные тома,
безвозвратно очищая сохранённые сервисами данные.

</details>

Дальше: [практические примеры](../02_examples/) и
[упражнения](../03_exercises/README.md) по Docker.
