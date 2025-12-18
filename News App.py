import requests


api_key='738f015055404c33ba411ed6da886264'

user_choice=input('what type of news are you interested in ? : ')

url=f"https://newsapi.org/v2/everything?q={user_choice}\n&apiKey={api_key}"

r=requests.get(url)

data=r.json()

if 'articles'in data:

    for news in data['articles']:

        print(news['title'])
        
        print('-------------------------------')

    else:
          print('news not found')
else:
      print('invalid choise')


     