# Site Assados Valério's

Site institucional responsivo feito com Python e Flask para o Assados Valério's.

## O que está incluído

- Página inicial completa com destaques, galeria, localização e pedido rápido.
- Cardápio organizado por categorias, sem inventar preços.
- Página de história da marca.
- Página de contato, horários e acesso ao Google Maps.
- Formulário que monta a mensagem e abre o WhatsApp.
- Botão flutuante do WhatsApp com animação.
- 16 imagens gastronômicas produzidas e otimizadas para a web.
- SEO básico, dados estruturados, sitemap, robots.txt e página 404.
- Layout adaptado para computador, tablet e celular.

## Rodar no computador

1. Crie e ative um ambiente virtual:

   ```bash
   python -m venv .venv
   ```

   Windows:

   ```bash
   .venv\Scripts\activate
   ```

   Linux ou macOS:

   ```bash
   source .venv/bin/activate
   ```

2. Instale as dependências:

   ```bash
   pip install -r requirements.txt
   ```

3. Inicie o site:

   ```bash
   python app.py
   ```

4. Abra `http://127.0.0.1:5000` no navegador.

## Publicação

O projeto também está preparado para servidores compatíveis com Gunicorn. O comando de produção é:

```bash
gunicorn app:app
```

## Informações configuradas

- WhatsApp: (11) 99844-9198
- Instagram: @assadosvalerios
- Endereço: Rua Açafrão, 15 — Jardim Matarazzo, São Paulo — SP
- Horários: terça a sexta, 11h30 às 15h30; sábado e domingo, 10h às 16h

Para alterar esses dados, edite o dicionário `BUSINESS` no arquivo `app.py`.
