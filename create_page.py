import os
import html

def create_html_page(product, article_text):
    # HTML-Escaping für alle Benutzereingaben zur XSS-Prävention
    title = html.escape(product['title'])
    description = html.escape(product['description'])
    link = html.escape(product['link'])
    # Artikeltext escapen und dann Zeilenumbrüche konvertieren
    escaped_article = html.escape(article_text).replace("\n", "<br>")
    
    template = f"""
    <!DOCTYPE html>
    <html lang="de">
    <head>
        <meta charset="UTF-8">
        <title>{title}</title>
        <meta name="description" content="{description}">
        <style>
            body {{ font-family: sans-serif; max-width: 700px; margin: auto; padding: 20px; }}
            .cta {{ background-color: #ff6600; color: white; padding: 10px 20px; display: inline-block; text-decoration: none; border-radius: 5px; }}
        </style>
    </head>
    <body>
        <h1>{title}</h1>
        <p>{description}</p>
        <hr>
        <article>{escaped_article}</article>
        <br><a href="{link}" class="cta">Jetzt kaufen</a>
    </body>
    </html>
    """

    filename = product["title"].lower().replace(" ", "_") + ".html"
    filepath = f"articles/{filename}"

    os.makedirs("articles", exist_ok=True)
    with open(filepath, "w", encoding="utf-8") as f:
        f.write(template)

    return filepath
