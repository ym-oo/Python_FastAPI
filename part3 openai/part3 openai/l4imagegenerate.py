from openai import OpenAI

client = OpenAI(
  api_key= "API KEY"
)

# response = client.images.generate(
#     model="dall-e-2",
#     prompt="Doberman dog with T-shirt",
#     size="256x256", # "256x256" , "512x512" , "1024x1024" , "1024x1792" , "1792x1024"
#     quality="standard", #"standard" , "hd"
#     n=1, # number of image quantity
# )

# print(response)
# print(response.data[0].url)
# print(response.data[1].url)



def generateimage(prompt,size="256x256",quality="standard",n=1):
  try:
    response = client.images.generate(
      model="dall-e-2",
      prompt=prompt,
      size=size, 
      quality=quality,
      n=n, 
    )
      
    return [img.url for img in response.data]
  
  except Exception as e:
    print(f"Error found : {e}")
    return []



def main():
  print("Dell-E Image Generator Version 2 , (type 'exit' to stop app)")

  while True:
    prompt = input("Enter your image prompt: ").strip()

    if prompt.lower() == "exit":
      print("Exiting Image Generator")
      break 

    # getimgurls = generateimage(prompt)
    getimgurls = generateimage(prompt,"256x256","standard",3)

    if getimgurls:
      print(f"Generate Image Result")
      for i,getimgurl in enumerate(getimgurls,start=1):
        print(f"{i}. {getimgurl}")
    else:
      print(f"Failed to generate image, Please try again.")




if __name__ == "__main__":
  main()


# 21GN
# python3 l4imagegenerate.py 
# https://platform.openai.com/docs/guides/image-generation