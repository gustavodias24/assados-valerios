import os
from datetime import date
from urllib.parse import quote

from flask import Flask, Response, redirect, render_template, request, url_for


app = Flask(__name__)


BUSINESS = {
    "name": "Assados Valério's",
    "phone_display": "(11) 99844-9198",
    "phone_digits": "5511998449198",
    "whatsapp_url": (
        "https://wa.me/5511998449198?text="
        "Ol%C3%A1%2C%20quero%20mais%20informa%C3%A7%C3%B5es."
    ),
    "instagram_url": "https://www.instagram.com/assadosvalerios/",
    "instagram_handle": "@assadosvalerios",
    "maps_url": "https://maps.app.goo.gl/wSVyQyaheJfKjLqF6?g_st=awb",
    "address": "Rua Açafrão, 15 — Jardim Matarazzo, São Paulo — SP",
    "short_address": "R. Açafrão, 15 — Jardim Matarazzo",
    "hours_week": "Terça a sexta, 11h30 às 15h30",
    "hours_weekend": "Sábado e domingo, 10h às 16h",
}


MENU_ITEMS = [
    {
        "slug": "frango-assado",
        "name": "Frango assado",
        "category": "assados",
        "category_label": "Clássicos da brasa",
        "description": "Dourado por fora, suculento por dentro e preparado com tempero da casa.",
        "image": "img/ai/02_frango_assado.webp",
        "featured": True,
    },
    {
        "slug": "costela-assada",
        "name": "Costela assada",
        "category": "assados",
        "category_label": "Clássicos da brasa",
        "description": "Assada lentamente para ficar macia, saborosa e soltando do osso.",
        "image": "img/ai/03_costela_assada.webp",
        "featured": True,
    },
    {
        "slug": "cupim-recheado",
        "name": "Cupim recheado no bafo",
        "category": "especiais",
        "category_label": "Assados especiais",
        "description": "Cupim macio, recheado e preparado no bafo para concentrar todo o sabor.",
        "image": "img/ai/04_cupim_recheado.webp",
        "featured": True,
    },
    {
        "slug": "medalhao-fraldinha",
        "name": "Medalhão de fraldinha",
        "category": "especiais",
        "category_label": "Assados especiais",
        "description": "Fraldinha recheada em espiral, tostada na brasa e servida bem suculenta.",
        "image": "img/ai/05_medalhao_fraldinha.webp",
        "featured": True,
    },
    {
        "slug": "pernil-assado",
        "name": "Pernil assado",
        "category": "assados",
        "category_label": "Clássicos da brasa",
        "description": "Casquinha dourada, carne macia e aquele aroma que anuncia o almoço.",
        "image": "img/ai/06_pernil_assado.webp",
        "featured": True,
    },
    {
        "slug": "linguica-artesanal",
        "name": "Linguiça artesanal",
        "category": "assados",
        "category_label": "Clássicos da brasa",
        "description": "Grelhada no ponto, dourada e perfeita para completar o churrasco.",
        "image": "img/ai/07_linguica_artesanal.webp",
        "featured": False,
    },
    {
        "slug": "almoco-completo",
        "name": "Almoço completo",
        "category": "refeicoes",
        "category_label": "Refeições",
        "description": "Carne assada, arroz, feijão, farofa e vinagrete em uma refeição caprichada.",
        "image": "img/ai/08_almoco_delivery.webp",
        "featured": True,
    },
    {
        "slug": "acompanhamentos",
        "name": "Acompanhamentos",
        "category": "refeicoes",
        "category_label": "Refeições",
        "description": "Arroz, farofa, maionese, vinagrete e opções para montar uma mesa completa.",
        "image": "img/ai/11_acompanhamentos.webp",
        "featured": False,
    },
    {
        "slug": "pudim",
        "name": "Pudim Valério's",
        "category": "sobremesas",
        "category_label": "Para finalizar",
        "description": "Cremoso, com calda de caramelo e sabor de sobremesa feita em casa.",
        "image": "img/ai/09_pudim.webp",
        "featured": False,
    },
    {
        "slug": "acai",
        "name": "Açaí Valério's",
        "category": "sobremesas",
        "category_label": "Para finalizar",
        "description": "Açaí cremoso com acompanhamentos para deixar do seu jeito.",
        "image": "img/ai/10_acai.webp",
        "featured": False,
    },
]


@app.context_processor
def inject_globals():
    return {
        "business": BUSINESS,
        "menu_items": MENU_ITEMS,
        "current_year": date.today().year,
    }


@app.after_request
def add_security_headers(response):
    response.headers["X-Content-Type-Options"] = "nosniff"
    response.headers["X-Frame-Options"] = "SAMEORIGIN"
    response.headers["Referrer-Policy"] = "strict-origin-when-cross-origin"
    response.headers["Permissions-Policy"] = "camera=(), microphone=(), geolocation=()"
    return response


@app.get("/")
def home():
    featured = [item for item in MENU_ITEMS if item["featured"]][:6]
    return render_template("index.html", active_page="home", featured=featured)


@app.get("/cardapio")
def menu():
    categories = [
        ("assados", "Clássicos da brasa"),
        ("especiais", "Assados especiais"),
        ("refeicoes", "Refeições e acompanhamentos"),
        ("sobremesas", "Para finalizar"),
    ]
    grouped_menu = [
        {
            "slug": slug,
            "label": label,
            "products": [item for item in MENU_ITEMS if item["category"] == slug],
        }
        for slug, label in categories
    ]
    return render_template(
        "cardapio.html", active_page="menu", grouped_menu=grouped_menu
    )


@app.get("/nossa-historia")
def about():
    return render_template("sobre.html", active_page="about")


@app.get("/contato")
def contact():
    return render_template("contato.html", active_page="contact")


@app.post("/pedido")
def order():
    customer_name = request.form.get("name", "").strip()[:80]
    chosen_item = request.form.get("item", "Quero conhecer as opções").strip()[:100]
    preferred_day = request.form.get("day", "").strip()[:40]
    details = request.form.get("details", "").strip()[:500]

    lines = ["Olá, quero fazer um pedido no Assados Valério's!"]
    if customer_name:
        lines.append(f"Meu nome: {customer_name}")
    lines.append(f"Tenho interesse em: {chosen_item}")
    if preferred_day:
        lines.append(f"Dia de preferência: {preferred_day}")
    if details:
        lines.append(f"Detalhes: {details}")
    lines.append("Pode me informar disponibilidade e valores?")

    target = f"https://wa.me/{BUSINESS['phone_digits']}?text={quote(chr(10).join(lines))}"
    return redirect(target, code=303)


@app.get("/robots.txt")
def robots():
    body = "User-agent: *\nAllow: /\nSitemap: /sitemap.xml\n"
    return Response(body, mimetype="text/plain")


@app.get("/sitemap.xml")
def sitemap():
    routes = [
        url_for("home", _external=True),
        url_for("menu", _external=True),
        url_for("about", _external=True),
        url_for("contact", _external=True),
    ]
    nodes = "".join(f"<url><loc>{route}</loc></url>" for route in routes)
    body = f'<?xml version="1.0" encoding="UTF-8"?><urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">{nodes}</urlset>'
    return Response(body, mimetype="application/xml")


@app.errorhandler(404)
def not_found(_error):
    return render_template("404.html", active_page=""), 404


if __name__ == "__main__":
    app.run(
        host="0.0.0.0",
        port=int(os.getenv("PORT", "5000")),
        debug=os.getenv("FLASK_DEBUG") == "1",
    )
