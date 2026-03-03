from typing import Optional

from fastapi import Body, FastAPI, Response, status, HTTPException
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

@app.post("/posts", status_code=status.HTTP_201_CREATED)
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
def get_posts(id:int | None = None): 
     return {"data": posts}

@app.get("/posts/{id}")
def get_post(id: int, response: Response):
     
     post = get_posts_stored(id)
     print(post)
     if not post:
          #response.status_code = status.HTTP_404_NOT_FOUND
          #return {"message": f"post with id: {id} was not found"}
          raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=f"post with id{id} was not found")

     return {"post details": f"post with id : {id} is post: {post}"}
#Title, content str, caegory, draft, date, 

def find_index_post(id):
     for i, p in enumerate(posts):
          if p['id'] == id:
               return i
          
@app.delete("/posts/{id}")
def delete_post(id: int, status_code=status.HTTP_204_NO_CONTENT):
     post_ind = find_index_post(id)
     if not post_ind:
          raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=f"could not find  post with id{id}")
     posts.pop(post_ind)

     return Response(status_code=status.HTTP_204_NO_CONTENT)

@app.put("/posts/{id}")
def update_post(id:int, post: Post):
     post_ind = find_index_post(id)
     if not post_ind:
          raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=f"could not find  post with id{id}")
     post_dict = post.model_dump()
     post_dict['id'] = id
     posts[post_ind] = post_dict
     
     return {"message": post_dict}