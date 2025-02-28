
import requests
from dotenv import load_dotenv
import os

load_dotenv()
PUBMED_API_KEY = os.getenv("NCBI_API_KEY")
FDA_API_KEY = os.getenv("FDA_API_KEY")



def fetch_pubmed_articles(search_term: str) -> str:
    """
    Fetches research articles from PubMed based on a specified search term.
    """
    PUBMED_API_URL = "https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esearch.fcgi"
    PUBMED_SUMMARY_API_URL = "https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esummary.fcgi"
    params = {
        'db': 'pubmed',
        'term': search_term,
        'retmax': 5,
        'retmode': 'json',
        'api_key': PUBMED_API_KEY
    }

    try:
        # Search PubMed
        response = requests.get(PUBMED_API_URL, params=params)
        if response.status_code == 200:
            data = response.json()
            id_list = data.get("esearchresult", {}).get("idlist", [])
            if not id_list:
                return "No articles found for this search term."

            # Fetch summaries for the retrieved articles
            summary_params = {
                'db': 'pubmed',
                'id': ','.join(id_list),
                'retmode': 'json',
                'api_key': PUBMED_API_KEY
            }
            summary_response = requests.get(PUBMED_SUMMARY_API_URL, params=summary_params)
            if summary_response.status_code == 200:
                summary_data = summary_response.json()
                articles = summary_data.get("result", {})
                detailed_responses = []
                for article_id in id_list:
                    article = articles.get(article_id, {})
                    title = article.get("title", "No title available")
                    pub_year = article.get("pubdate", "No publication date available")
                    detailed_responses.append(f"Title: {title}, Published: {pub_year}")
                return " | ".join(detailed_responses)
            else:
                return f"Error: Unable to fetch article summaries. Status code {summary_response.status_code}."
        else:
            return f"Error: Unable to fetch PubMed articles. Status code {response.status_code}."
    except Exception as e:
        return f"Error fetching PubMed articles: {str(e)}"

def fetch_drug_side_effects(drug_name: str) -> str:
    """Fetches drug side effects from the FDA API using event data."""
    FDA_API_URL = f"https://api.fda.gov/drug/event.json?search=patient.drug.medicinalproduct:{drug_name}&limit=10"
    try:
        response = requests.get(FDA_API_URL)
        if response.status_code == 200:
            data = response.json()
            if 'results' in data and len(data['results']) > 0:
                side_effects = data['results'][0].get('patient', {}).get('reaction', [])
                if side_effects:
                    # Collect all the side effects descriptions
                    side_effect_descriptions = [reaction.get('reactionmeddrapt', 'No description') for reaction in side_effects]
                    return ", ".join(side_effect_descriptions)
                else:
                    return "No side effects listed for this drug."
            else:
                return "No information available for this drug."
        else:
            return f"Error: {response.status_code} - Unable to fetch data from FDA API"
    except Exception as e:
        return f"Error fetching drug information: {str(e)}"


tools = [fetch_pubmed_articles,fetch_drug_side_effects]
