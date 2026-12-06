from fastapi import FastAPI, Request
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates

app = FastAPI()

app.mount("/static", StaticFiles(directory="static"), name="static")

templates = Jinja2Templates(directory="templates")
posts: list[dict[str, str]] = [
    {
        "id": 1,
        "author": " Stanley Agwu",
        "title": "Learning AI integrations",
        "content": "AI is the World's cutting edge technology at the moment.",
        "date": "April 20, 2026",

    },
        {
        "id": 2,
        "author": " Jane Doe",
        "title": "Python is the language of AI",
        "content": "Python is a great language for Science, technology and Artificial Intelligence.",
        "date": "April 25, 2026",

    },
]

@app.get("/", include_in_schema=False, name="home")
@app.get("/posts", include_in_schema=False, name="posts")
def home(request: Request):
    return templates.TemplateResponse(request, "home.html", { "posts": posts, "title": "Home" })

@app.get("/api/posts")
def get_posts():
    return posts