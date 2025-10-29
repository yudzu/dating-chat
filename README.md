# Simple Dating Chat
## Сборка и запуска контейнера
`docker compose up --build`
## Эндпоинты
- API: http://localhost:8000
- WebSocket: ws://localhost:8000/ws/chat
- Все сообщения: GET http://localhost:8000/chat/messages?token=jwt&matchId=1
## Схема работы
1. Получение истории сообщений (GET http://localhost:8000/chat/messages?token=jwt&matchId=1)
2. Подключение к веб-сокету (ws://localhost:8000/ws/chat?token=jwt&matchId=1)
3. При успешном подключении возвращается json вида `{"info": "connected to match 1"}`
4. Для отправки нового сообщения в веб-сокет нужно отправить json вида `{"content": "Привет!"}`