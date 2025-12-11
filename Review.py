import requests
import webbrowser
import urllib.parse

def main():    
    print("Welcome to the NYT AND TMDB Headline Search App! - Hendrik Antonides")
    API_KEY = '9G95o2qXKyAa9xvBJwmlLPA739qrlJW1'
    url = "https://api.nytimes.com/svc/search/v2/articlesearch.json?"

    filter_word = input("Enter your keyword: ")
    display = input(f"Do you want the image to display on the web browser? (Yes/No): ")
    type_of_material = "Review"
    section_name = "Movies"

    params = {
        'fq': 'typeOfMaterials:("' + type_of_material + '") AND section.name:("' + section_name + '") AND headline.default:("' + filter_word + '")',
        'api-key': API_KEY 
        }

    response = requests.get(
        url,
        params=params
    )

    #response = requests.get(request)
    data = response.json()

    try:
        for doc in data['response']['docs']:
            title = 'N/A'

            for keyword in doc.get('keywords', []):
                if keyword.get('name') == 'Title':
                    title = keyword.get('value', 'N/A').replace(" (Movie)", "")
                    break
            
            extraInfo = getAdditional(title)

            print("-" * 40)
            print("Title:", title)
            print("Headline:", doc.get('headline', {}).get('main', 'N/A'))
            headline = doc.get('headline', {}).get('print_headline', 'N/A')
            print("Print Headline:", headline)
            print("Abstract:", doc.get('abstract', 'N/A'))
            print("Document Type:", doc.get('document_type', 'N/A'))
            thumbnail_url = doc.get('multimedia', {}).get('default', {}).get('url', 'N/A')
            print("Thumbnail Url:", thumbnail_url)
            print("Web Url:", doc.get('web_url', 'N/A'))
            writer = doc.get('byline', {}).get('original', 'N/A')
            print("Writer:", writer)
            print("Publication Date:", doc.get('pub_date', 'N/A'))
            print("-" * 40)
            if extraInfo:
                print("Additional Information from TMDB:")
                for key, value in extraInfo.items():
                    print(f"{key.capitalize()}: {value}")
            else:
                print("No Additional Information Found from TMDB.")
            print("-" * 40)

            if display.lower() == 'yes' and thumbnail_url != 'N/A': {
                webbrowser.open(thumbnail_url),
                print("Image opened in web browser.")
            }

    except:
        print("-" * 40)
        print("No articles found for the given keyword.")
        print("-" * 40)

    print("Amount of Articles Found:", len(data['response']['docs']))
    print("Thank you for using the NYT AND TMDB Headline Search App!")

def getAdditional(title):
    TMDB_BEARER_TOKEN = 'eyJhbGciOiJIUzI1NiJ9.eyJhdWQiOiJjYmMzZjM5NzczOTA2ZTA1OWZjYzc1NTM4YmIyOWI3MSIsIm5iZiI6MTc2NTQ1MzM3Ny41MjksInN1YiI6IjY5M2FhZTQxZDMzZmY2NTgxMzFmZjNjNSIsInNjb3BlcyI6WyJhcGlfcmVhZCJdLCJ2ZXJzaW9uIjoxfQ._NINQThr_iGR7Yu-eLv0DEqWriUONTIvJFwstB3mFp0'
    url = "https://api.themoviedb.org/3"

    if (title or title != 'N/A'):
        ID = getID(title, TMDB_BEARER_TOKEN, url)
        if ID:
            extraInfo = getMovieInfo(ID, TMDB_BEARER_TOKEN, url)
            return extraInfo
    return None

def getMovieInfo(ID, TMDB_BEARER_TOKEN, endpoint):
    #Needs to be encoded to work in URL
    #encoded_params = urllib.parse.urlencode(ID)
    #print(f"Encoded Params: {encoded_params}")
    url = f'{endpoint}/movie/{ID}'

    headers = {
        'Authorization': f'Bearer {TMDB_BEARER_TOKEN}',
        'Accept': 'application/json'
    }
    
    try:
        response = requests.get(url, headers=headers)
        
        response.raise_for_status() 
        
        data = response.json()
        if data:
            return {
                'Runtime': str(data.get('runtime', 'N/A')),
                'Homepage': str(data.get('homepage', 'N/A')),
                'Original_Language': str(data.get('original_language', 'N/A')),
                'Status': str(data.get('status', 'N/A')),
                'Vote_Average': str(data.get('vote_average', 'N/A')),
                'Vote_Count': str(data.get('vote_count', 'N/A')),
                'Popularity': str(data.get('popularity', 'N/A'))
            }
        else:
            print("No Extra information found for the given title.")
        return {}
    except requests.exceptions.RequestException as e:
        print(f"An error occurred: {e}")
        return {}


def getID(Title, TMDB_BEARER_TOKEN, endpoint):

    query_params = {
        'query': Title,
    }
    #Needs to be encoded to work in URL
    encoded_params = urllib.parse.urlencode(query_params)
    url = f'{endpoint}/search/movie?{encoded_params}'

    headers = {
        'Authorization': f'Bearer {TMDB_BEARER_TOKEN}',
        'Accept': 'application/json'
    }
    
    try:
        response = requests.get(url, headers=headers)
        response.raise_for_status() 
        if (response.status_code == 200):
            data = response.json()
            results = data.get('results', [])
            if results:
                for result in results:
                    if result.get('title').lower() == Title.lower():
                        return result.get('id')
                return None
            else:
                print("No results found for the given title.")
                return None

    except requests.exceptions.RequestException as e:
        print(f"An error occurred: {e}")

main()