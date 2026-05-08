# Social Media Analytics Platform

## Course

Programming 3

## Project Title

Social Media Analytics Platform

## Project Description

Social Media Analytics Platform is a Flask web application that allows users to manage and analyze social media posts.

The user can sign up, log in, add posts, view posts, delete posts, and see analytics about post engagement.

The project applies software architecture concepts such as SOLID principles, Design Patterns, Functional Programming, RESTful API, and Metaprogramming.

---

## Features

- User sign up
- User login
- User logout
- Add social media posts
- View user posts
- Delete posts
- Dashboard summary
- Post analytics
- RESTful API
- Authentication protection
- Service layer
- Functional programming
- Design patterns
- Decorators for logging and authentication

---

## Technologies Used

- Python
- Flask
- HTML
- CSS
- REST API
- JSON

---

## Project Structure

```text
social_media_analytics/
│
├── app.py
│
├── patterns/
│   ├── singleton.py
│   ├── observer.py
│   ├── command.py
│   └── flyweight.py
│
├── services/
│   └── post_service.py
│
├── utils/
│   ├── decorators.py
│   └── pure_functions.py
│
├── templates/
│   ├── signup.html
│   ├── login.html
│   ├── dashboard.html
│   ├── add_post.html
│   ├── posts.html
│   └── analytics.html
│
└── static/
    └── style.css
```

---

## How to Run

### 1. Install Flask

```bash
pip install flask
pip install -r requirements.txt
```

Or:

```bash
py -m pip install flask
```

### 2. Run the Project

```bash
py app.py
```

### 3. Open in Browser

```text
http://127.0.0.1:5000
```

---

## Pages

| Page | Description |
|---|---|
| `/signup` | Create a new user account |
| `/login` | Login page |
| `/dashboard` | Shows total posts, likes, comments, and shares |
| `/add-post` | Add a new social media post |
| `/posts` | View and delete posts |
| `/analytics` | Show engagement analytics |

---

## API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | `/api/posts` | Get all posts for the logged-in user |
| POST | `/api/posts` | Create a new post |
| DELETE | `/api/posts/<id>` | Delete a post by ID |
| GET | `/api/analytics` | Get analytics data as JSON |

---

## Engagement Formula

```text
Engagement = Likes + Comments + Shares
```

Example:

```text
100 + 20 + 5 = 125
```

---

## SOLID Principles

### Single Responsibility Principle

Each file has one clear responsibility.

- `app.py` handles routes and responses
- `post_service.py` handles post operations
- `pure_functions.py` handles analytics calculations
- `decorators.py` handles authentication and logging

### Open Closed Principle

The project can be extended without changing old code.

For example, new analytics functions can be added in `pure_functions.py`.

### Liskov Substitution Principle

Observer classes follow the same structure.

Both `LoggerObserver` and `AnalyticsObserver` use the same `update()` method.

### Interface Segregation Principle

The project is divided into small files and classes.

No class handles unrelated responsibilities.

### Dependency Inversion Principle

Routes depend on `PostService` instead of writing post logic directly inside `app.py`.

---

## Design Patterns Used

### Singleton Pattern

File:

```text
patterns/singleton.py
```

Used in:

```text
AppConfig
```

Purpose:

The application configuration is created once and reused.

It stores:

- App name
- Secret key
- Debug mode

---

### Observer Pattern

File:

```text
patterns/observer.py
```

Used when a post is added or deleted.

Observers:

- `LoggerObserver`
- `AnalyticsObserver`

Purpose:

When post data changes, all observers get notified.

Example terminal output:

```text
Logger: New post added on Instagram by amr
Analytics Updated: New post added on Instagram by amr
```

---

### Command Pattern

File:

```text
patterns/command.py
```

Used for:

- Create post
- Delete post

Classes:

- `CreatePostCommand`
- `DeletePostCommand`

Purpose:

Each action is placed inside a command class with an `execute()` method.

---

### Flyweight Pattern

File:

```text
patterns/flyweight.py
```

Used for platform data.

Examples:

```text
Instagram → Photo Sharing
Twitter → Microblogging
Facebook → Social Network
TikTok → Video Sharing
```

Purpose:

The platform data is shared instead of repeated in every post.

---

## Functional Programming

File:

```text
utils/pure_functions.py
```

The project uses pure functions for analytics calculations.

Functions:

- `calculate_engagement()`
- `calculate_total_engagement()`
- `calculate_average_engagement()`
- `find_best_post()`
- `find_best_platform()`

These functions take input and return output without changing session, database, or external data.

---

## Metaprogramming

File:

```text
utils/decorators.py
```

The project uses decorators.

### login_required

Protects private pages.

Used with:

```python
@login_required
```

### log_action

Logs the called route in the terminal.

Used with:

```python
@log_action
```

Example terminal output:

```text
Route called: dashboard
Route called: add_post
Route called: analytics
```

---

## Service Layer

File:

```text
services/post_service.py
```

The service layer handles post operations.

It includes:

- Get all posts
- Get user posts
- Create post
- Delete post

This keeps the business logic outside `app.py`.

---

## Authentication

The project uses Flask session to track logged-in users.

Private pages are protected using:

```python
@login_required
```

Protected pages:

- Dashboard
- Add Post
- Posts
- Analytics
- API endpoints

---

## Example API Response

### GET `/api/posts`

```json
{
  "status": "success",
  "posts": [
    {
      "id": 1,
      "username": "amr",
      "platform": "Instagram",
      "platform_category": "Photo Sharing",
      "content": "Test API Post",
      "likes": 100,
      "comments": 20,
      "shares": 5
    }
  ]
}
```

### GET `/api/analytics`

```json
{
  "status": "success",
  "analytics": {
    "total_engagement": 125,
    "average_engagement": 125.0,
    "best_engagement": 125,
    "best_platform": "Instagram"
  }
}
```

---

## Demo Flow

1. Open the project
2. Create a new account
3. Login
4. Add a post
5. View posts
6. Open dashboard
7. Open analytics
8. Test API endpoints

---

## Discussion Summary

This project is not only Flask pages.

It is built using software architecture concepts.

The routes are separated from the business logic.

Analytics calculations are written as pure functions.

Authentication and logging are handled using decorators.

The project applies four design patterns:

- Singleton
- Observer
- Command
- Flyweight

The project also provides RESTful API endpoints for posts and analytics.

---

## Author

Amr Ahmed Attia