from fastapi import FastAPI

app = FastAPI()

text_posts = {1: {"title": "New Post", "desc": "new post v1"}}

@app.get("/post")
def get_all_posts():
    return text_posts

@app.get("/post/{id}")
def get_post(id: int):
    return text_posts.get(id)