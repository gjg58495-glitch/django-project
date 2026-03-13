# Django Add API

A complete Django project that exposes a `POST /add/` endpoint.

## Endpoint

**POST** `/add/`

### Request body

```json
{
  "a": 1,
  "b": 2
}
```

### Response body

```json
{
  "result": 3
}
```

## Project structure

```text
django_add_project/
├── addproject/
├── api/
├── manage.py
├── README.md
└── requirements.txt
```

## How to run

### 1. Create and activate a virtual environment

#### Windows

```bash
python -m venv venv
venv\Scripts\activate
```

#### Linux / macOS

```bash
python3 -m venv venv
source venv/bin/activate
```

### 2. Install dependencies

```bash
pip install -r requirements.txt
```

### 3. Apply migrations

```bash
python manage.py migrate
```

### 4. Start the development server

```bash
python manage.py runserver
```

The server will usually start at:

```text
http://127.0.0.1:8000/
```

## Test the endpoint

### Using curl

```bash
curl -X POST http://127.0.0.1:8000/add/ \
  -H "Content-Type: application/json" \
  -d '{"a": 1, "b": 2}'
```

Expected response:

```json
{"result": 3}
```

## Notes

- The project uses `@csrf_exempt` for the API endpoint so it can be tested easily with tools like Postman or curl.
- If the request method is not POST, the server returns `405 Method Not Allowed`.
- If the JSON is invalid or a value is missing, the server returns `400 Bad Request`.

## Run tests

```bash
python manage.py test
```
