
from fastapi import FastAPI
#다른 도메인(react)에서 이 fastAPI서버에 들어올 수 있게 허락
from fastapi.middleware.cors import CORSMiddleware
from fastapi import Request

app = FastAPI()

#실제로 fastAPI 객체에 '외부 손님'도 들어오도록 허용
app.add_middleware(
    CORSMiddleware,
    #localhost -> 지금 내 컴퓨터, :3000 -> react의 포트.
    allow_origins = ["http://localhost:3000"],   #외부 손님이 오는 포트 이름
    allow_credentials = True,                    #쿠키, 인증 정보 전송 허용
    allow_methods = ["*"],                      #GET, POST, PUT, DELETE 등 모든 메서드 허용
    allow_headers = ["*"]                       #모든 헤더 허용
)

#@app.get() -> app이라는 객체에 get 요청이 들어온 경우
@app.get("/")
async def root():
    return{"message":"hello, python!"}

@app.post('/chat')
async def chat(request : Request):
    data = await request.json()
    
    user_message = data.get('message', '')
    return {'response':f'챗봇 응답 : {user_message}를 받았습니다.'}

#이 객체를 실행시킬 때(개발버전)
#uvicorn app:app --reload
#유비콘 실행, app.py라는 파일의, app 객체를 찾아서(FastAPI 객체)
#--reload : 수정사항 있으면 바로 반영 

#이 객체를 실행시킬 때(서버버전)
#uvicorn app:app --host 0.0.0.0 --port 0000 --workers 1
# --host : 서버(나)에게 찾아올 손님의 주소
# --port : fastapi의 포트 번호!
# workers : app.py가 몇개 떠 있을거냐?


# def app() :
#     print()


# if __name__ == '__main__':
#     app()