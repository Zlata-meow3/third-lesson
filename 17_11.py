#CGI-Common Gateway Interface
#работает очень долго, сейчас не актуален
#дз почитать на википедии историю созданиия nginx
#FCGI/mod_python-fast CGI
#WSGI-web server gateway interface
#когда запущен главный процесс, он слушает порт (80), при появлении запроса он сощдает поток от своего процесса
# для каждого запроса новый поток
'''
from wsgiref.simple_server import make_server
def app(environ,start_response):
    status='200 OK'
    headers=[('Content-Type','text/plain;charset=utf-8'),]
    start_response(status,headers)
    return[b'hello,world']
with make_server('',8000,app) as httpd:
    print("Сервер запущен на http://localhost:8000")
    httpd.serve_forever()
    
#дз 2 почитать про flask- история создания

from flask import Flask
app= Flask(__name__)
@app.route('/')
def hello():
    return 'Hello, world'
if __name__=='__main__':
    app.run()

from flask import Flask,jsonify, request
import time
import random
app=Flask(__name__)
@app.route('/')
def index():
    return '<h1>Привет от синхронного сервера!</h1>'
@app.route('/api/data')
def get_data():
    time.sleep(2)
    return jsonify({
        'message':'Данные получены',
        'value': random.randint(1,100)
        })
@app.route('/api/echo',methods=['POST'])
def echo():
    data=request.get_json(silent=True)
    return jsonify({'received':data})
if __name__=='__main__':
    app.run(debug=True,port=5000)

result=db.query("Долгий SQL запрос")
result=await db.guery("Долгий SQL")
Event Loop #один поток
#Задача А: запрос к БД-await
#Задача Б: запрос к API- await
#задча B: чтение файла - await
#Задача А: данные пришли
#Задача Б: данные пришли
#дз прочитать про состояние гонки

import asyncio
async def task(name,delay):
    print(f"[{name}] начал работу")
    await asyncio.sleep(delay)
    print(f"[{name}] закончил работу")
asinc def main():
    await asyncio.gather(
        task("A",2),
        task("B",1),
        task("C",5))
    asyncio.run(main())
''' 
#ASGI-Asynchronous Server Gateway Interface
#- Uvicorn
#-Hypercone
#-Daphne

#fastAPI
from fastapi import FastAPI
app=FastAPI()
@app.get("/")
async def root():
    return{"message":"hello,world"}

#aiohttp-что-то олдскульное
#асинхронность нужна в задачах: i/o - bound,cpu - bound



















