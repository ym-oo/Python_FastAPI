from openai import OpenAI 
from fastapi import FastAPI, Form, Request , WebSocket
from typing import Annotated

from fastapi.templating import Jinja2Templates
from fastapi.responses import HTMLResponse
from fastapi.staticfiles import StaticFiles # need when want to call our css file or smt  # https://fastapi.tiangolo.com/reference/staticfiles/?h=staticfiles

import os 
from dotenv import load_dotenv
load_dotenv() 

app = FastAPI() 

client = OpenAI(
  api_key = os.getenv("OPENAI_API_KEY")
)

templates = Jinja2Templates(directory="templates")

# Mount static directory
app.mount("/static",StaticFiles(directory="static"),name="static")



# => Chat Log and Keep History ( http://127.0.0.1:8000/docs )

# exe 1 

# chatlogs = []

chatlogs = [{
  "role":"system",
  "content":"You are a joker,\
    tell the joke for web development." # \ mean next new line
}]


datas = []


# => Template (http://127.0.0.1:8000/)


@app.post('/',response_class=HTMLResponse)
async def chat(request:Request,userinput:Annotated[str,Form()]):

  chatlogs.append({"role":"user","content":userinput})

  datas.append(userinput)

  completion = client.chat.completions.create(
      model="gpt-3.5-turbo",
      # store=False,
      messages=chatlogs,
      temperature = 0.6   # .5 (0 to 2)
  )

  botresponse = completion.choices[0].message.content 
  chatlogs.append({"role":"assistant","content":botresponse})
  datas.append(botresponse)

  return templates.TemplateResponse(
    "layout.html",{"request":request,"datas":datas}
  )



@app.get("/",response_class=HTMLResponse)
async def chatpage(request:Request):
  return templates.TemplateResponse(
    # request= request,name = "layout.html"
    # "layout.html",{"request":request}

    # request= request,name = "layout.html",context={"datas":datas}
    "layout.html",{"request":request,"datas":datas} # get old class
  )





# Image Generate 
# => Template (htpp://127.0.0.1:8000/image)


@app.get("/image",response_class=HTMLResponse)
async def image(request:Request):
  return templates.TemplateResponse(
    # request = request,name = "image.html"
    "image.html",{"request":request,"data":None,"error":None}
  )


@app.post('/image',response_class=HTMLResponse)
async def generateimage(request:Request,userinput:Annotated[str,Form()]):
  
  error = None
  data = None 

  try:
    completion = client.images.generate(
      model="dall-e-2",
      prompt=userinput,
      size="256x256",
      n=1,
    )

    botresponse = completion.data[0].url 

    if not completion.data or not botresponse:
      raise ValueError ("No image generated")

    # updated data to the template 
    return templates.TemplateResponse(
      request = request,name = "image.html",context={"data":botresponse}
      # "image.html",{"request":request,"data":botresponse}
    )
  
  except Exception as e:
    return templates.TemplateResponse(
      "image.html",{"request":request,"datas":datas,"error":f"Error generate image : {str(e)}"}
    )


# https://fastapi.tiangolo.com/reference/templating/
#https://fastapi.tiangolo.com/advanced/custom-response/?h=htmlresponse#return-an-htmlresponse-directly/

# template example 
# https://fastapi.tiangolo.com/advanced/templates/#using-jinja2templates

# uvicorn main:app --reload 

# 28ER 