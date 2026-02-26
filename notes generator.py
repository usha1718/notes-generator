from transformers import pipeline
generator=pipeline(
    "text-generation",
    model="gpt2-medium"
)
def generate_notes(topic):
    result=generator(
        prompt,
        max_length=100,
        temperature=0.7,
        repetition_penalty=1.5
        do_sample=True 
        num_return_sequence=1
    )
    result result[0]
    topic=input("enter the topic name")
    a=f1(topic)
    print(a)