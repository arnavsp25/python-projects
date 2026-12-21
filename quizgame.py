class Quiz:
    def __init__(self,text,answer):
        self.text=text
        self.answer=answer
q_b=[
    {"text":"the slug bird is green?(true/false)","answer":"true"},
    {"text":"peacock is national bird of india?(true/false)","answer":"true"},
    {"text":"dollar is indian currency?(true/false)","answer":"false"}
    {"text":"delhi is capital of india?(true/false)","answer":"true"}
    {"text":"ganga is religious river?(true/false)","answer":"true"}
]
score=0
for i in range(3):
    nq=Quiz(q_b[i]["text"],q_b[i]["answer"])
    choice=input("Q)"+ nq.text +": ")
    if choice==q_b[i]["answer"]:
        print("you got it correct..!!!")
        score+=1
        print("score: ",score,"/",i+1)
    else:
        print("you answer is wrng...!!!")
        print("score: ",score,"/",i+1)
print("game over!!")



