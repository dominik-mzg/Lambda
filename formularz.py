import boto3
import urllib.parse
import base64

def lambda_handler(event, context):
    # odczytanie z formularza
    body = event['body']
    if event.get('isBase64Encoded'):
        body = base64.b64decode(body).decode('utf-8')
    
    # zamiana na slownik
    dane = urllib.parse.parse_qs(body)
    
    imie = dane.get('imie', ['Brak'])[0]
    email = dane.get('email', ['Brak'])[0]
    wiadomosc = dane.get('wiadomosc', ['Brak'])[0]

    #Wysyla na SES
    boto3.client('ses', region_name='us-east-1').send_email(
        Source='dominikmazgaj1234@gmail.com',
        Destination={'ToAddresses': ['dominikmazgaj1234@gmail.com']},
        Message={
            'Subject': {'Data': f'Kontakt od: {imie}'},
            'Body': {'Text': {'Data': f'Od: {imie}\nEmail: {email}\n\nWiadomość: {wiadomosc}'}}
        }
    )

    return {
        'statusCode': 302,
        'headers': {'Location': 'https://dominik-mazgaj.cloud/'}
    }
