from groq import Groq

client = Groq(
    api_key= "API_KEY_HERE",
)




def askai(question):

    completion = client.chat.completions.create(

         model="llama-3.3-70b-versatile",

        messages=[
            {
                "role": "user",
                "content": question
            }
        ]

    )

    return completion.choices[0].message.content


print(askai("Hello"))