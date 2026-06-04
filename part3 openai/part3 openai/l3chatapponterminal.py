# => Chat Log & Keep History 

from openai import OpenAI

client = OpenAI(
  api_key = "API KEY" )

def getuserinput():
  return input("User: ").strip()


def getbotresponse(chatlogs):
  try:
    completion = client.chat.completions.create(
      model="gpt-3.5-turbo",
      store=False,
      messages=chatlogs,
      temperature = 0.6   # .5 (0 to 2)
    )
    return completion.choices[0].message.content
  except Exception as e:
    print(f"Error Found: {e}")
    return "Sorry, something went wrong. Please try again."

def chat():
    chatlogs = []
    print("Start chatting with the bot (type 'exit' to stop app!)")

    while True:
      userinput = getuserinput()

      if userinput.lower() == "exit":
        break 

      chatlogs.append({"role":"user","content":userinput})
      botresponse = getbotresponse(chatlogs)

      chatlogs.append({"role":"assistant","content":botresponse})
      print(f"Assistant: {botresponse}")


chat()

# 25CB