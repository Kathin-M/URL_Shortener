# URL Shortener

A small URL-shortening app built by hand with FastAPI and MongoDB. The code is hand-written; this README, admittedly, got a little AI assistance.

Enter a URL in the web form to store it and get a five-character short code. Visiting the generated short URL redirects to the original address.

## How it works

1. The home page at `/` serves `static/index.html`, which contains a URL form.
2. Submitting the form sends a `GET` request to `/submit/` with the URL in the `furl` query parameter.
3. The app generates a five-character lowercase-alphanumeric code and inserts the original URL and code into MongoDB.
4. The app responds with the configured base URL followed by the code.
5. A request to `/{alias}` looks up that code in MongoDB and redirects to the saved URL.

The MongoDB database is named `URLS` and the collection is named `data`. Each stored document has this shape:

```json
{
  "url": "https://example.com/",
  "shortend": "a1b2c"
}
```

The field is currently spelled `shortend` in the application.

## Requirements

- Python 3.11 or newer
- A MongoDB instance or MongoDB Atlas connection string
- The Python packages used by the app: FastAPI, Uvicorn, PyMongo, and python-dotenv

## Run locally

1. Clone the repository and move into its directory.
2. (Optional, but recommended) Create and activate a virtual environment:

   ```bash
   python -m venv .venv
   source .venv/bin/activate
   ```

   On Windows PowerShell, activate it with:

   ```powershell
   .venv\Scripts\Activate.ps1
   ```

3. Install the dependencies:

   ```bash
   pip install fastapi uvicorn pymongo python-dotenv
   ```

4. Create a `.env` file in the project root:

   ```dotenv
   URL=mongodb://localhost:27017
   localhost=http://127.0.0.1:8000/
   ```

   `URL` is the MongoDB connection URI. `localhost` is the base URL returned when creating a short link; include the scheme and a trailing slash. For a deployed app, set it to the public address where the app can be reached.

5. Start the development server from the project root:

   ```bash
   uvicorn main:app --reload
   ```

6. Open [http://127.0.0.1:8000](http://127.0.0.1:8000) in your browser.

The `.env` file is ignored by Git. Keep credentials and other private configuration out of committed files.

## HTTP endpoints

| Method | Path | Purpose |
| --- | --- | --- |
| `GET` | `/` | Serves the URL submission page. |
| `GET` | `/submit/?furl=<URL>` | Creates a short code and returns the configured base URL plus that code. |
| `GET` | `/{alias}` | Looks up an alias and redirects to its original URL. |

For example, after starting the app, you can submit a URL from the form. The resulting link will look like `http://127.0.0.1:8000/a1b2c` when using the local configuration above.

## Current scope and known limitations

- Codes are randomly generated from lowercase letters and digits. The app does not currently check for a code collision before inserting it.
- Links are stored in MongoDB without an expiration time.
- There is no authentication, custom alias support, analytics, or link-management interface.
- The app expects the MongoDB service and environment variables to be configured. Database and unknown-alias errors are printed by the server, but there is not yet a user-friendly error page or API error response for them.
- `localhost` is the literal environment-variable name the app reads for its returned base URL; changing it to a conventional name such as `BASE_URL` requires updating `main.py` as well.

## Project layout

```text
.
├── main.py          # FastAPI app and MongoDB-backed URL handling
├── static/
│   └── index.html   # Basic URL submission form
├── dbtest.py        # Small MongoDB connection-check script
└── .gitignore       # Ignores local environment and Python cache files
```

`dbtest.py` loads the same `URL` setting from `.env` and attempts to connect to MongoDB. Run it from the project root if you want to check the database connection:

```bash
python dbtest.py
```
