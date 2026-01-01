from fastapi import FastAPI, HTTPException
from app.schema import PostCreate
from app.db import Post, create_db_and_tables, get_async_session
from sqlalchemy.ext.asyncio import AsyncSession
from contextlib import asynccontextmanager

@asynccontextmanager
async def lifespan(app:FastAPI):
    await create_db_and_tables()
    yield
app=FastAPI(lifespan=lifespan)

#data returned from our endpoint either has to be pydantic object or python dictionary
# generally for simple data a valid dict is a valid json
text_posts={1:{"title":"first post", "content":"this is content"}}
@app.get("/post")
def get_all_posts():
    return text_posts
#python checks the data that goes into the function, there are 3 ways ot send data in
# path, query, body
#we accept body data with something called schema
@app.get("/post/{id}")
def get_post_by_id(id:int):
    if id not in text_posts:
        raise HTTPException(status_code=404, detail="post not found")
    return text_posts.get(id)

@app.post("/posts")
def create_post(post:PostCreate)->PostCreate: #whatever we are returning from this function is of type PostCreate
    new_post={"title":post.title, "content":post.content}
    text_posts[max(text_posts.keys())+1]=new_post
#python validates the api based on the types that you set 
    return new_post