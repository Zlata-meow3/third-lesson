import os
import requests
#Этап 1.
name=input("Введите имя: ")
try:
    agee=requests.get('https://api.agify.io', params={'name': name}, timeout=20)
    agee.raise_for_status()
    agee=agee.json()

    genger=requests.get('https://api.genderize.io', params={'name': name}, timeout=20)
    genger.raise_for_status()
    genger=genger.json()

    age=agee.get("age")
    gender=genger.get("gender")
    prob=genger.get("probability")

    if prob is None or gender is None:
        female_prob = None
    elif gender == "female":
        female_prob = round(prob * 100)
    else:
        female_prob = round((1 - prob) * 100)
    print(f"Цель: {name}. Вероятный возраст: {age}. Вероятность женского пола: {female_prob}%.")
    
    #Этап 2.
    user_id=3
    headers={'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) SecretAgentBot/1.0',
        'Accept-Language': 'ru-RU,ru;q=0.9'}

    posts=requests.get('https://jsonplaceholder.typicode.com/posts',
                         params={'userId': user_id}, headers=headers, timeout=20)
    posts.raise_for_status()
    posts=posts.json()

    print(f"Получено постов: {len(posts)}")
    print(f"Заголовок первого поста: {posts[0]['title']}")
    
    #Этап 3.
    age=38
    female_prob=99
    report={"name": name,
        "age": age,
        "female_prob": female_prob,
        "posts_count": len(posts)}

    resp=requests.post('https://httpbin.org/post', json=report, timeout=20)
    resp.raise_for_status()
    print("Сервер принял как JSON:", resp.json()['json'])
    
    #Этап 4.
    photo=requests.get('https://picsum.photos/400/300', stream=True, timeout=20)
    photo.raise_for_status()
    with open('evidence.jpg', 'wb') as f:
        for chunk in photo.iter_content(chunk_size=1024):
            f.write(chunk)
    print(f"Размер файла: {os.path.getsize('evidence.jpg')} байт")
    
except requests.exceptions.RequestException as e:
    print("Связь потеряна. ПРОВАЛ:", e)

#Этап 5.
print("\nПроверка нестабильной связи")

#Ошибка 404
try:
    r=requests.get('https://httpbin.org/status/404', timeout=20)
    r.raise_for_status()
except requests.exceptions.HTTPError as e:
    print("Агент, сервер ответил ошибкой (HTTPError):", e)
except requests.exceptions.RequestException as e:
    print("Другая сетевая ошибка:", e)

#Таймаут
try:
    r=requests.get('https://httpbin.org/delay/6', timeout=3)
    r.raise_for_status()
except requests.exceptions.Timeout:
    print("Алё, алё? Вас слишком долго не слышно(Timeout). Перезвоните позже.")
except requests.exceptions.RequestException as e:
    print("Другая сетевая ошибка:", e)

print("Скрипт завершён без падения.")

