import requests
data = '2012-08-09'

 resultado=requests.get('https://api.nasa.gov/planetary/apod?api_key=GuAAwtyxLIW6WgcWexy017nmmChjG2kF26Djdfbl&date={}'.format(data))
print(resultado.json())