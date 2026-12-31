# LinkedIn-style Post & Notification API

A backend that shows how posting, following and notifications work in a social network like LinkedIn. When a user publishes a post, every follower gets a notification.

## Features

- Registration and login with JWT authentication and bcrypt password hashing
- View, update and soft-delete your own profile
- Follow other users
- Create posts and read a feed from the people you follow
- Automatic notifications to followers on every new post

## Tech stack

Python, FastAPI, SQLAlchemy 2.0, PostgreSQL, Pydantic

## How notifications work

1. User B follows user A, which adds a row to `followers`.
2. User A creates a post.
3. A SQLAlchemy `after_insert` event on `Post` looks up A's followers.
4. One row per follower is added to `notifications`, in the same transaction as the post.
5. User B reads them with `GET /notifications/`.

## Project structure

```
app/
  auth/          register, login, JWT helpers
  user/          profile endpoints and services
  follow/        follow endpoints and services
  post/          post and feed endpoints
  notification/  post event listener and notification endpoint
  model/         database models
  database/      engine and session
logs/            logging helper
settings.py      environment configuration
```

## Setup

You need Python 3.10+ and a running PostgreSQL server.

```bash
git clone https://github.com/YOUR_USERNAME/YOUR_REPO.git
cd YOUR_REPO
python -m venv venv
venv\Scripts\activate          # Windows
source venv/bin/activate       # macOS / Linux
pip install -r requirements.txt
```

Create the database, copy `.env.example` to `.env` and fill in your values. Then run:

```bash
uvicorn app.main:app --reload
```

Tables are created on startup. Interactive API docs are at http://127.0.0.1:8000/docs

## API endpoints

| Method | Path | Auth | Description |
|---|---|---|---|
| POST | `/register/` | No | Create an account |
| POST | `/login/` | No | Get an access token |
| GET | `/user/get_user` | Yes | Your profile |
| GET | `/user/get_all_User` | Yes | List users |
| PATCH | `/user/update_user` | Yes | Update your profile |
| DELETE | `/user/delete_user` | Yes | Soft-delete your account |
| POST | `/follow/users/{user_id}/` | Yes | Follow a user |
| GET | `/follow/following` | Yes | Who you follow |
| POST | `/Post/` | Yes | Create a post |
| GET | `/Post/` | Yes | Your feed |
| GET | `/notifications/` | Yes | Your notifications |

For protected endpoints, send `Authorization: Bearer <token>`. Tokens expire after 30 minutes.

## Possible improvements

- Unfollow, likes and comments
- Update and delete posts
- Pagination
- Background tasks for notifying large follower lists
- Database migrations and automated tests
