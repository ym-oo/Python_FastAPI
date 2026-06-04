from openai import OpenAI

client = OpenAI(
  api_key = "API KEY"
)


# exe 1
# completion = client.chat.completions.create(
#     model="gpt-3.5-turbo",
#     messages=[{
#         "role": "system",
#         "content": "You are a helpful assistant."
#     }]
# )

# print(completion)



# exe 2 

# completion = client.chat.completions.create(
#     model="gpt-3.5-turbo",
#     messages=[{
#         "role": "system",
#         "content": "You are a helpful assistant."
#     },
#     {
#         "role": "user",
#         "content": "Who is the owner of meta ?"
#     }]
# )

# print(completion)



# exe 3
# completion = client.chat.completions.create(
#     model="gpt-3.5-turbo",
#     messages=[{
#         "role": "system",
#         "content": "You are a helpful assistant."
#     },
#     {
#         "role": "assistant",
#         "content": "Mark Zuckerberg is the owner of meta."
#     },
#     {
#         "role": "user",
#         "content": "Where is located ?"
#     }]
# )

# print(completion)





# => temperature (0 to 2)

# completion = client.chat.completions.create(
#     model="gpt-3.5-turbo",
#     store=False,
#     messages=[{
#         "role": "system",
#         "content": "You are a helpful assistant."
#     },
#     {
#         "role": "user",
#         "content": "write 1 joke about the web developer."
#     }],
#     temperature = 1.5   # .5 (0 to 2)
# )

# print(completion)






# => exe 2

completion = client.chat.completions.create(
    model="gpt-3.5-turbo",
    store=False,
    messages=[{
        "role": "system",
        "content": "You are a helpful assistant."
    },
    {
        "role": "user",
        "content": "write 1 joke about the web developer."
    }],
    temperature = 0.6   # .5 (0 to 2)
)

print(completion.choices[0].message.content)


# python3 l1extgenerate.py

# 25OT