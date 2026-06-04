# => Chat Log & Keep History 

from openai import OpenAI

client = OpenAI(
  api_key = "API KEY"
)

chatlogs = []

while True:
  userinput = input("Enter your idea : ")

  if userinput.lower() == "exit":
    break 

  chatlogs.append({"role":"user","content":userinput})

  completion = client.chat.completions.create(
      model="gpt-3.5-turbo",
      store=True,
      messages=chatlogs,
      temperature = 0.6   # .5 (0 to 2)
  )

  botresponse = completion.choices[0].message.content
  chatlogs.append({"role":"assistant","content":botresponse})
  print(botresponse)
