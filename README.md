# Трекер привычек

Полноценное SPA: фронтенд на **Vue 3 (Vite)**, бэкенд на **Django + DRF**, авторизация через **Google OAuth** (`django-allauth`).

---

## Запуск

### Backend

```bash
cd backend
python -m venv .venv
source .venv/bin/activate          # Windows: .venv\Scripts\activate
pip install -r requirements.txt
python manage.py migrate
python manage.py createsuperuser
python manage.py runserver         # http://localhost:8000
```

### Frontend

```bash
cd frontend
cp .env.example .env               # вставьте VITE_GOOGLE_CLIENT_ID
npm install
npm run dev                        # http://localhost:5173
```

---

## Настройка Google OAuth

1. [Google Cloud Console](https://console.cloud.google.com/) → APIs & Services → Credentials → Create OAuth 2.0 Client ID (Web application).
2. **Authorized JavaScript origins**: `http://localhost:5173`
3. **Authorized redirect URIs**: `http://localhost:8000/accounts/google/login/callback/`
4. Скопируйте Client ID и Client Secret.
5. `frontend/.env` → `VITE_GOOGLE_CLIENT_ID=<ваш Client ID>`
6. Откройте Django Admin (`http://localhost:8000/admin/`), войдите как суперпользователь.
7. **Social applications → Add** → Provider: Google, Name: Google, Client ID и Secret Key из п.4.
8. Перенесите `example.com` / `localhost` из «Available sites» в «Chosen sites».

---

## API

| Метод  | URL                                   | Описание                         |
| ------ | ------------------------------------- | -------------------------------- |
| GET    | `/api/habits/`                        | Список привычек пользователя     |
| POST   | `/api/habits/`                        | Создать привычку (`title`, `target`) |
| PATCH  | `/api/habits/{id}/`                   | Изменить название / дневную цель |
| DELETE | `/api/habits/{id}/`                   | Удалить                          |
| POST   | `/api/habits/{id}/counter/increment/` | +1 к счётчику за сегодня         |
| POST   | `/api/habits/{id}/counter/decrement/` | −1 к счётчику за сегодня         |
| POST   | `/api/habits/{id}/counter/reset/`     | Сбросить счётчик за сегодня      |
| POST   | `/api/auth/google/`                   | Вход через Google (access_token) |
| GET    | `/api/auth/user/`                     | Текущий пользователь             |
| POST   | `/api/auth/logout/`                   | Выход                            |
| GET    | `/api/csrf/`                          | Получить CSRF cookie             |

---

## Модель данных и архитектура

- **`Habit`** — `owner`, `title`, `target` (дневная цель, сколько раз выполнить), `created_at`.
- **`HabitLog`** — `habit`, `date`, `count`; уникальность по паре `(habit, date)`.
- **Статус дня** (`done` / `in-progress` / `missed`) считается относительно `target`
  функцией `compute_status(count, target)` — единый источник правды для модели и API.
- Лог за сегодня **не создаётся при чтении** (`GET`): он подгружается через
  `Prefetch(..., to_attr="today_logs")` одним запросом на весь список (без N+1).
  Запись в `HabitLog` происходит только при действиях со счётчиком.

---

## Покрытие лабораторных

| Лаба        | Реализовано                                                                              |
| ----------- | ---------------------------------------------------------------------------------------- |
| Лаб 2       | `HabitForm`: добавление по `@keyup.enter`; `HabitItem`: инлайн-редактирование и удаление |
| Лаб 3       | `HabitCounter`: кнопки +1/−1 (`@click`), Reset по `@mouseover`                           |
| Лаб 4 з.1   | Метод `needTrim(title)` — `trim().toLowerCase()` в `HabitItem`                           |
| Лаб 4 з.3   | `v-else-if`: баннер при `habits.length > 3`                                              |
| Лаб 4 з.4   | `v-if`: особое сообщение при `habits.length === 5`                                       |
| Лаб 4.2 з.1 | `:class="statusClass"` — `done` / `in-progress` / `missed`                               |
| Лаб 4.2 з.2 | Метод `progressLabel(count)` — строка с числом выполнений                                |
| Лаб 4.2 з.3 | Чтение `habit.title`, `habit.created_at`, `habit.today_log.count` из объекта             |
| Лаб 16      | Модели `Habit`/`HabitLog`, миграции, ORM-фильтрация по `owner` в `get_queryset`          |
| AUT         | Google OAuth через `allauth`, `SocialApp` в админке, суперпользователь                   |
