# Portfólio · Daniane Souza

Portfólio profissional de Daniane Souza, Junior Software Developer no Porto.

**Ver online:** [danianesouza.github.io](https://danianesouza.github.io/)

Página única em português e inglês, com modo claro e escuro, e uma página de caso por projeto:

| Projeto | Stack | Página |
| --- | --- | --- |
| GameCat | Laravel 13, PHP 8.3, MySQL, React | [projetos/gamecat.html](https://danianesouza.github.io/projetos/gamecat.html) |
| API de Encomendas | Node.js, Express, JWT, GitHub Actions | [projetos/api-encomendas.html](https://danianesouza.github.io/projetos/api-encomendas.html) |
| Clínica Veterinária | C#, .NET 10, Windows Forms, SQL Server | [projetos/clinica-veterinaria.html](https://danianesouza.github.io/projetos/clinica-veterinaria.html) |

## Estrutura

```
index.html               página principal
projetos/*.html          páginas de caso (geradas)
assets/css/site.css      estilos partilhados (tokens de cor e tipo no topo)
assets/js/site.js        língua PT/EN, tema claro/escuro e vídeo
assets/img/              capturas dos projetos e fotografia
assets/cv/               CV em PDF (PT e EN)
_ferramentas/            scripts que geram as páginas de projeto
```

## Editar as páginas de projeto

As páginas em `projetos/` são geradas a partir de `_ferramentas/build_projetos.py`. Para mudar um texto, edita esse ficheiro e corre:

```bash
python3 _ferramentas/build_projetos.py
```

A pasta `_ferramentas/` começa por `_`, por isso o GitHub Pages não a publica.

## Tecnologias

HTML, CSS e JavaScript simples, sem frameworks nem build. Letras do Google Fonts: Space Grotesk, Inter e JetBrains Mono.

## Contacto

[LinkedIn](https://www.linkedin.com/in/danianesouza/) · [GitHub](https://github.com/DanianeSouza)
