from typing import Optional

from fastapi import Body, FastAPI
from pydantic import BaseModel
from random import randint, randrange


app = FastAPI()

class Post(BaseModel):
     title: str
     content: str
     draft: bool = False
     rating: Optional[int] = None
     id: int

@app.get("/")
def root():
     return {"message": "Hello World"}


posts = [{
     "title": "title of post 1",
     "content": "content of post 1",
     "id": 1
},
     {
     "title": "title of post 1",
     "content": "content of post 1",
     "id": 2
}
]

@app.post("/posts")
def create_posts(new_posts:  Post):
     post_dict = new_posts.model_dump()
     post_dict['id'] = randrange(9, 1000000)
     
     posts.append(post_dict)
     print(posts)

     return {"data": post_dict}

def get_posts_stored(id):
     for post in posts:
          if post['id'] == id:
               return post
          
@app.get("/posts")
def get_posts(): 
     return {"data": posts}

@app.get("/posts/{id}")
def get_post(id: int ):
     
     post = get_posts_stored(id)
     print(post)

     return {"post details": f"post with id : {id} is post: {post}"}
#Title, content str, caegory, draft, date, 