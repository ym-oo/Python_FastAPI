from fastapi import FastAPI ,Body

app = FastAPI()

@app.get('/')
async def greet():
  return {"message":"Hello World!"}


@app.get('/about')
async def about():
  return {"message":"Hello I am About Page!"}



POSTS = [
  {"id":1,"title":"This is new post 1","category":"news","user_id":1},
  {"id":2,"title":"This is new post 2","category":"sport","user_id":1},
  {"id":3,"title":"This is new post 3","category":"news","user_id":1},
  {"id":4,"title":"This is new post 4","category":"health","user_id":1},
  {"id":5,"title":"This is new post 5","category":"news","user_id":1},
  {"id":6,"title":"This is new post 6","category":"sport","user_id":1},
  {"id":7,"title":"This is new post 7","category":"news","user_id":2},
  {"id":8,"title":"This is new post 8","category":"education","user_id":2},
  {"id":9,"title":"This is new post 9","category":"news","user_id":2},
  {"id":10,"title":"This is new post 10","category":"education","user_id":2},
]



@app.get('/posts')
async def allposts():
  return POSTS



# => Path Parameters ( single data )

@app.get('/posts/intro')
async def intropost():
  return {"message":"This is post introduction."}



# @app.get('/posts/{dynamicparam}')
# async def getparam(dynamicparam:str):
#   return {"dynamic param":dynamicparam}





# method 1 
# @app.get('/posts/{category}')
# async def getpostsbycategory(category:str):
#   for post in POSTS:
#     if post["category"].casefold() == category.casefold():
#       return post

# method 2
# @app.get('/posts/{category}')
# async def getpostsbycategory(category:str):
#   for post in POSTS:
#     if post.get("category").casefold() == category.casefold():
#       return post


@app.get('/posts/{title}')
async def getpostsbytitle(title:str):
  for post in POSTS:
    # if post.get["title"].casefold() == title.casefold():
    if post.get("title").casefold() == title.casefold():
      return post


      



# => Query Parameters ( multi datas ) ?category=xxx

# method 1
# @app.get('/posts/{userid}/')
# async def getusercategorybyquery(userid:int,category:str):
#   datas = []
#   for post in POSTS:
#     if post.get("user_id") == userid:
#       if post.get("category").casefold() == category.casefold():
#         datas.append(post)
#   return datas




# method 2
# @app.get('/posts/{userid}/')
# async def getusercategorybyquery(userid:int,category:str):
#   datas = []
#   for post in POSTS:
#     if post.get("user_id") == userid and post.get("category").casefold() == category.casefold():
#         datas.append(post)
#   return datas




# method 3
# @app.get('/posts/{userid}/')
# async def getusercategorybyquery(userid:int,category:str):
#   datas = []
#   for post in POSTS:
#     if (post.get("user_id") == userid and
#     post.get("category").casefold() == category.casefold()):
#         datas.append(post)
#   return datas



# method 4
@app.get('/posts/{userid}/')
async def getusercategorybyquery(userid:int,category:str):
  datas = []
  for post in POSTS:
    if post.get("user_id") == userid and \
    post.get("category").casefold() == category.casefold():
        datas.append(post)
  return datas





# => post() , POST can have a body that has additional information 


@app.post('/createmsg')
async def createmsg():
  return {"message":"New message created successfully."}





@app.post('/posts/createpost')
async def createpost(newpost=Body()):
  POSTS.append(newpost)
  return {"message":"New post created."}

#  {"id":11,"title":"This is new post 10","category":"education","user_id":2}




# => put() , PUT can have a body that has additional information 

@app.put('/posts/updatepost')
async def updatepost(updatepost=Body()):
  for x in range(len(POSTS)):
    # if POSTS[x]["id"] == updatepost["id"]:
    if POSTS[x].get("id") == updatepost["id"]:
        POSTS[x] = updatepost
  return {"message":"Update Successfully."}


#  {"id":2,"title":"This is new post 20","category":"sport","user_id":1}





# => delete() 

@app.delete('/posts/deletepost')
async def deletepost(postid:int):
  for x in range(len(POSTS)):
    # if POSTS[x]["id"] == postid:
    if POSTS[x].get("id") == postid:
        POSTS.pop(x)
        break
  return {"message":"Delete Successfully."}





# uvicorn post:app --reload
# localhost:8000/docs


# 25DD