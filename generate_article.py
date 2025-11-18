import requests

def generate_article(product):
    prompt = (
        f"Schreibe einen SEO-optimierten Blogartikel über folgendes Produkt:\n\n"
        f"Titel: {product['title']}\n"
        f"Beschreibung: {product['description']}\n"
        f"Call-to-Action: Jetzt kaufen unter {product['link']}\n\n"
        f"Stil: informativ, überzeugend, für Einsteiger geeignet.\n\n"
    )

    try:
        response = requests.post("http://localhost:1234/v1/completions", json={
            "model": "local-model",  # z. B. "mistral" – je nach LM Studio Modell
            "prompt": prompt,
            "max_tokens": 700,
            "temperature": 0.7,
        }, timeout=30)
        
        # HTTP-Fehlerstatus prüfen
        response.raise_for_status()
        
        # JSON-Antwort validieren
        json_data = response.json()
        if "choices" not in json_data or not json_data["choices"]:
            raise ValueError("API-Antwort enthält keine 'choices'")
        
        if "text" not in json_data["choices"][0]:
            raise ValueError("API-Antwort enthält kein 'text' Feld")
        
        return json_data["choices"][0]["text"].strip()
    
    except requests.exceptions.RequestException as e:
        raise RuntimeError(f"Fehler bei API-Anfrage: {e}")
    except (KeyError, ValueError) as e:
        raise RuntimeError(f"Ungültiges API-Antwortformat: {e}")
