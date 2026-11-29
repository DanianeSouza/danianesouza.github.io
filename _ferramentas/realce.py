# Realce de sintaxe simples (sem dependências) para os excertos de código do portfólio.
# Gera HTML com <span class="k|s|c|f|n"> que o site.css pinta com as cores do tema.
import html
import re

PALAVRAS = {
    'php': r'\b(public|private|function|return|fn|new|use|class|static|void|string|true|false|null|in_array|collect)\b',
    'js': r'\b(const|let|var|function|return|require|if|throw|new|module|exports|test|for|of|true|false)\b',
    'cs': r'\b(public|private|static|readonly|string|bool|return|using|new|true|false|class|namespace)\b',
}


def realcar(codigo, lang):
    codigo = codigo.strip('\n')
    regex_js = r'(?P<r>(?<== )/(?![/*])(?:\\.|\[(?:\\.|[^\]])*\]|[^/\n])+/[gimsuy]*)|' if lang == 'js' else ''
    padrao = re.compile(
        regex_js +
        r'(?P<c>//[^\n]*|/\*.*?\*/|\#[^\n]*)'
        r'|(?P<s>"(?:\\.|[^"\\])*"|\'(?:\\.|[^\'\\])*\'|`[^`]*`)'
        r'|(?P<k>' + PALAVRAS[lang] + r')'
        r'|(?P<n>\b\d+\b)'
        r'|(?P<f>\b[A-Za-z_][A-Za-z0-9_]*(?=\())',
        re.S)
    out, pos = [], 0
    for m in padrao.finditer(codigo):
        out.append(html.escape(codigo[pos:m.start()]))
        tipo = m.lastgroup
        if tipo == 'c' and lang != 'php' and m.group().startswith('#'):
            out.append(html.escape(m.group()))
        else:
            out.append(f'<span class="{tipo}">{html.escape(m.group())}</span>')
        pos = m.end()
    out.append(html.escape(codigo[pos:]))
    return ''.join(out)


def bloco(codigo, lang, ficheiro, url, nota_pt, nota_en):
    nome = {'php': 'PHP', 'js': 'JavaScript', 'cs': 'C#'}[lang]
    return (f'<figure class="code"><figcaption><a href="{url}"><code>{html.escape(ficheiro)}</code></a>'
            f'<span class="lang">{nome}</span></figcaption>'
            f'<pre><code>{realcar(codigo, lang)}</code></pre>'
            f'<p class="note"><span lang="pt">{nota_pt}</span><span lang="en">{nota_en}</span></p></figure>')
