from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()

class Input(BaseModel):
    name:str

@app.post('/predict')
def predict(data:Input):
    word = data.name.lower()

# Industry Detection Rules

    if 'shop' in word or 'kart' in word or 'store' in word or 'mart' in word or 'buy' in word:
        industry = 'Ecommerce'

    elif 'fit' in word or 'gym' in word or 'health' in word or 'well' in word or 'yoga' in word:
        industry = 'Fitness & Wellness'

    elif 'tech' in word or 'soft' in word or 'code' in word or 'app' in word or 'digital' in word:
        industry = 'Technology'

    elif 'food' in word or 'eat' in word or 'meal' in word or 'cafe' in word or 'kitchen' in word:
        industry = 'Food & Beverage'

    elif 'travel' in word or 'trip' in word or 'tour' in word or 'holiday' in word or 'fly' in word:
        industry = 'Travel & Tourism'

    elif 'bank' in word or 'pay' in word or 'loan' in word or 'money' in word or 'cash' in word:
        industry = 'Finance & Banking'

    elif 'med' in word or 'care' in word or 'pharma' in word or 'clinic' in word or 'heal' in word:
        industry = 'Healthcare'

    elif 'edu' in word or 'learn' in word or 'study' in word or 'school' in word or 'academy' in word:
        industry = 'Education'

    elif 'home' in word or 'furn' in word or 'decor' in word or 'house' in word or 'interior' in word:
        industry = 'Home & Furniture'

    elif 'beauty' in word or 'glam' in word or 'style' in word or 'fashion' in word or 'cosmetic' in word:
        industry = 'Beauty & Fashion'

    elif 'auto' in word or 'car' in word or 'bike' in word or 'ride' in word or 'motor' in word:
        industry = 'Automobile'

    elif 'real' in word or 'estate' in word or 'property' in word or 'plot' in word or 'build' in word:
        industry = 'Real Estate'

    elif 'media' in word or 'film' in word or 'music' in word or 'news' in word or 'tv' in word:
        industry = 'Media & Entertainment'

    elif 'sport' in word or 'game' in word or 'play' in word or 'arena' in word or 'team' in word:
        industry = 'Sports'

    elif 'pet' in word or 'dog' in word or 'cat' in word or 'animal' in word:
        industry = 'Pet Care'

    elif 'green' in word or 'solar' in word or 'eco' in word or 'energy' in word:
        industry = 'Renewable Energy'

    else:
        industry = 'General Business'

    score = min(100, max(60, len(word)*10))

    return {
        'score': score,
        'industry': industry
    }