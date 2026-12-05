from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles

app = FastAPI()

# Source - https://stackoverflow.com/a/65917164
# Posted by do-me, modified by community. See post 'Timeline' for change history
# Retrieved 2026-12-05, License - CC BY-SA 4.0

app.mount("/", StaticFiles(directory="static",html = True), name="static")
