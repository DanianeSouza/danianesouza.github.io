# Gera as páginas de projeto do portfólio (projetos/*.html) a partir de um modelo comum.
# Correr na raiz do repositório: python3 _ferramentas/build_projetos.py
from pathlib import Path
from realce import bloco

RAIZ = Path(__file__).resolve().parent
if RAIZ.name == '_ferramentas':
    RAIZ = RAIZ.parent
OUT = RAIZ / 'projetos'
OUT.mkdir(exist_ok=True)


def b(pt, en):
    """Texto bilingue em linha."""
    return f'<span lang="pt">{pt}</span><span lang="en">{en}</span>'


def p(pt, en):
    return f'<p lang="pt">{pt}</p><p lang="en">{en}</p>'


def ul(items):
    pt = ''.join(f'<li>{a}</li>' for a, _ in items)
    en = ''.join(f'<li>{c}</li>' for _, c in items)
    return f'<ul lang="pt">{pt}</ul><ul lang="en">{en}</ul>'


def secao(titulo_pt, titulo_en, corpo):
    largo = ''
    marca = next((m for m in ('<figure class="diagram"', '<figure class="code"') if m in corpo), None)
    if marca:
        i = corpo.index(marca)
        j = corpo.index('</figure>', i) + len('</figure>')
        largo = f'<div class="wide">{corpo[i:j]}</div>'
        corpo = corpo[:i] + corpo[j:]
    return f'''
  <section class="case">
    <h2>{b(titulo_pt, titulo_en)}</h2>
    <div class="body">{corpo}</div>{largo}
  </section>'''


SETA = '<svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M15 18l-6-6 6-6"/></svg>'
PLAY = '<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M8 5v14l11-7z"/></svg>'

MODELO = '''<!DOCTYPE html>
<html lang="pt" data-lang="pt">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{titulo} · Daniane Souza</title>
<meta name="description" content="{descricao}">
<meta property="og:title" content="{titulo} · Daniane Souza">
<meta property="og:description" content="{descricao}">
<meta property="og:image" content="https://danianesouza.github.io/assets/img/{og}">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 32 32'%3E%3Crect width='32' height='32' rx='7' fill='%23a8524f'/%3E%3Ctext x='16' y='22' font-family='Arial' font-weight='700' font-size='16' fill='white' text-anchor='middle'%3EDS%3C/text%3E%3C/svg%3E">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=IBM+Plex+Sans:ital,wght@0,400;0,500;0,600;0,700;1,400&family=IBM+Plex+Mono:wght@400;500;600&display=swap" rel="stylesheet">
<link rel="stylesheet" href="../assets/css/site.css">
</head>
<body>
<header>
  <div class="wrap bar">
    <a class="brand" href="../index.html"><b aria-hidden="true">DS</b>Daniane Souza</a>
    <nav aria-label="Secções">
      <a href="../index.html#projetos">{nav_proj}</a>
      <a href="../index.html#sobre">{nav_sobre}</a>
      <a href="../index.html#competencias">{nav_comp}</a>
      <a href="../index.html#contacto">{nav_cont}</a>
    </nav>
    <div class="tools">
      <div class="seg" role="group" aria-label="Língua / Language">
        <button type="button" data-set-lang="pt" aria-pressed="true">PT</button>
        <button type="button" data-set-lang="en" aria-pressed="false">EN</button>
      </div>
      <button type="button" class="icon-btn" id="theme" aria-label="Mudar tema claro/escuro">
        <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" aria-hidden="true"><circle cx="12" cy="12" r="4"/><path d="M12 2v2M12 20v2M4.9 4.9l1.4 1.4M17.7 17.7l1.4 1.4M2 12h2M20 12h2M4.9 19.1l1.4-1.4M17.7 6.3l1.4-1.4"/></svg>
      </button>
    </div>
  </div>
</header>
<main>
 <div class="wrap">
  <div class="case-hero">
    <a class="crumb" href="../index.html#projetos">{seta}{voltar}</a>
    <h1>{h1}</h1>
    {lede}
    <dl class="case-facts">{factos}</dl>
    <p class="actions">{botoes}</p>
  </div>
  {capa}
  {secoes}
  <nav class="next" aria-label="Outros projetos">{outros}</nav>
 </div>
</main>
<footer><div class="wrap"><span>© 2026 Daniane Souza</span>{rodape}</div></footer>
<script src="../assets/js/site.js"></script>
</body>
</html>
'''

GITHUB_ICON = '<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M12 .5a12 12 0 0 0-3.8 23.4c.6.1.8-.3.8-.6v-2.2c-3.3.7-4-1.4-4-1.4-.6-1.4-1.4-1.8-1.4-1.8-1.1-.7.1-.7.1-.7 1.2.1 1.9 1.3 1.9 1.3 1.1 1.9 2.9 1.3 3.6 1 .1-.8.4-1.3.8-1.6-2.7-.3-5.5-1.3-5.5-5.9 0-1.3.5-2.4 1.2-3.2-.1-.3-.5-1.5.1-3.2 0 0 1-.3 3.3 1.2a11.5 11.5 0 0 1 6 0C17.3 4.6 18.3 5 18.3 5c.7 1.7.3 2.9.1 3.2.8.8 1.2 1.9 1.2 3.2 0 4.6-2.8 5.6-5.5 5.9.4.4.8 1.1.8 2.2v3.3c0 .3.2.7.8.6A12 12 0 0 0 12 .5z"/></svg>'


def factos(lista):
    return ''.join(f'<div><dt>{b(a, c)}</dt><dd>{b(d, e)}</dd></div>' for a, c, d, e in lista)


def seta_svg(d):
    return f'<path class="a" d="{d}"/>'


def caixa(x, y, w, h, t, s='', cls='n', tc='t', sc='s'):
    out = f'<rect class="{cls}" x="{x}" y="{y}" width="{w}" height="{h}" rx="8"/>'
    if s:
        out += f'<text class="{tc}" x="{x + w / 2}" y="{y + h / 2 - 4}" text-anchor="middle">{t}</text>'
        out += f'<text class="{sc}" x="{x + w / 2}" y="{y + h / 2 + 14}" text-anchor="middle">{s}</text>'
    else:
        out += f'<text class="{tc}" x="{x + w / 2}" y="{y + h / 2 + 5}" text-anchor="middle">{t}</text>'
    return out


DEFS = '<defs><marker id="m" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="ah" d="M0 0L10 5L0 10z"/></marker></defs>'


def linha(x1, y1, x2, y2):
    return f'<line class="a" x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" marker-end="url(#m)"/>'


# ---------------- diagramas ----------------
def diag_gamecat():
    w = 920
    s = f'<svg viewBox="0 0 {w} 250" role="img" aria-labelledby="dg-t"><title id="dg-t">Caminho de um pedido no GameCat</title>{DEFS}'
    xs = [0, 150, 300, 450]
    nomes = [('Rota', 'web.php · api.php'), ('Middleware', 'HTTPS · 2FA · bots'), ('Form Request', 'validação'), ('Controller', 'sem SQL')]
    for x, (t, sub) in zip(xs, nomes):
        s += caixa(x, 90, 130, 64, t, sub)
    for x in xs[:-1]:
        s += linha(x + 130, 122, x + 148, 122)
    s += caixa(620, 20, 150, 64, 'Service', 'escrita', 'n hi')
    s += caixa(620, 160, 150, 64, 'Query', 'leitura', 'n hi')
    s += f'<path class="a" d="M580 112 C600 112 600 52 618 52" marker-end="url(#m)"/>'
    s += f'<path class="a" d="M580 132 C600 132 600 192 618 192" marker-end="url(#m)"/>'
    s += caixa(800, 90, 120, 64, 'MySQL', 'DB::table', 'n db', 'db-t', 'db-s')
    s += f'<path class="a" d="M770 52 C790 52 790 112 798 112" marker-end="url(#m)"/>'
    s += f'<path class="a" d="M770 192 C790 192 790 132 798 132" marker-end="url(#m)"/>'
    s += '<text class="lab" x="695" y="245" text-anchor="middle">só estas duas camadas tocam na base de dados</text>'
    return s + '</svg>'


def diag_api():
    s = '<svg viewBox="0 0 920 210" role="img" aria-labelledby="da-t"><title id="da-t">Caminho de uma alteração até à main na API de Encomendas</title>' + DEFS
    s += caixa(0, 70, 140, 64, 'Pull request', 'ramo de trabalho')
    s += linha(140, 102, 168, 102)
    jobs = ['PS-01 sessão', 'PS-02 segredos', 'PS-03 SQL', 'PS-04 perfil', 'PS-05 dados', 'PS-06 deps']
    for i, j in enumerate(jobs):
        col, row = i % 3, i // 3
        s += caixa(170 + col * 150, 30 + row * 84, 138, 60, j, 'job no CI', 'n hi')
    s += '<text class="lab" x="389" y="200" text-anchor="middle">pipeline de segurança: um job por política</text>'
    s += linha(618, 102, 646, 102)
    s += caixa(648, 70, 120, 64, 'Revisão', 'CODEOWNERS')
    s += linha(768, 102, 796, 102)
    s += caixa(798, 70, 122, 64, 'main', 'protegida', 'n db', 'db-t', 'db-s')
    return s + '</svg>'


def diag_clinica():
    s = '<svg viewBox="0 0 920 300" role="img" aria-labelledby="dc-t"><title id="dc-t">Arquitetura de 3 camadas da Clínica Veterinária</title>' + DEFS
    s += caixa(150, 0, 620, 64, 'InterfaceLayer · Windows Forms', 'menus e formulários, sem SQL nem regras')
    s += linha(460, 64, 460, 84)
    s += caixa(150, 86, 620, 64, 'BusinessLayer', 'entidades, regras e cálculo das estatísticas', 'n hi')
    s += linha(460, 150, 460, 170)
    s += caixa(150, 172, 620, 64, 'DataLayer · ADO.NET', 'queries parametrizadas, ligação única em Ligacao.cs')
    s += linha(460, 236, 460, 256)
    s += caixa(340, 258, 240, 42, 'SQL Server', '', 'n db', 'db-t')
    return s + '</svg>'


def figura(svg, leg_pt, leg_en):
    return f'<figure class="diagram"><div class="scroll">{svg}</div><figcaption>{b(leg_pt, leg_en)}</figcaption></figure>'



COD_GAMECAT = bloco(r"""
public function test_so_queries_e_services_acedem_a_base_de_dados(): void
{
    // Leituras pertencem a app/Queries e escritas a app/Services.
    $raiz = str_replace('\\', '/', app_path()) . '/';
    $excecoes = ['Support/Auditoria.php'];

    $comDb = collect(new \RecursiveIteratorIterator(new \RecursiveDirectoryIterator(app_path())))
        ->filter(fn (\SplFileInfo $f) => $f->getExtension() === 'php')
        ->mapWithKeys(fn (\SplFileInfo $f) => [str_replace($raiz, '', str_replace('\\', '/', $f->getPathname())) => $f->getPathname()])
        ->reject(fn (string $caminho, string $relativo) => str_starts_with($relativo, 'Queries/') || str_starts_with($relativo, 'Services/') || in_array($relativo, $excecoes, true))
        // Só código: "DB::" num comentário não conta
        ->filter(fn (string $caminho) => preg_match('/^(?!\s*(\*|\/\/)).*\bDB::/m', file_get_contents($caminho)))
        ->keys()
        ->all();

    $this->assertSame([], $comDb, 'Usam DB:: fora de Queries/Services: ' . implode(', ', $comDb));
}
""", 'php', 'tests/Feature/ArquiteturaTest.php', 'https://github.com/DanianeSouza/GameCat/blob/main/tests/Feature/ArquiteturaTest.php',
    'Este teste percorre a pasta app/ e falha se algum ficheiro fora de Queries/ ou Services/ usar a base de dados. A arquitetura deixa de ser só uma regra escrita: passa a ser verificada em cada alteração.',
    'This test walks the app/ folder and fails if any file outside Queries/ or Services/ uses the database. The architecture stops being a written rule and is checked on every change.')

COD_API = bloco(r"""
// Gate da PS-05: não pode haver dados pessoais nem credenciais escritos em src/.
// Corre com: node --test seguranca/ps-05-dados-pessoais.js

// Hash de palavra-passe: um prefixo bcrypt ($2a$, $2b$ ou $2y$ e o custo),
// ou um campo passwordHash com um valor escrito no código.
const HASH_BCRYPT = /\$2[aby]\$\d{2}\$[./A-Za-z0-9]{20,}|\bpasswordHash\s*:\s*["'][^"']+["']/;
// Campo nif com um valor de 9 dígitos.
const NIF = /\bnif\s*:\s*["']?\d{9}\b/i;

test("PS-05: não há hashes de palavra-passe escritos em src/", () => {
  const achados = ondeAparece(HASH_BCRYPT);
  assert.deepStrictEqual(achados, [], "hash de palavra-passe encontrado em: " + achados.join(", "));
});

test("PS-05: não há NIF escritos em src/", () => {
  const achados = ondeAparece(NIF);
  assert.deepStrictEqual(achados, [], "NIF encontrado em: " + achados.join(", "));
});
""", 'js', 'seguranca/ps-05-dados-pessoais.js', 'https://github.com/DanianeSouza/API-Encomendas-Grupo-Indian-Lab/blob/main/seguranca/ps-05-dados-pessoais.js',
    'Fui a dona das políticas PS-05 e PS-06. Nenhuma ferramenta pronta detetava NIF nem hashes de palavras-passe no código (o gitleaks não os apanha), por isso criei este job de raiz. Ele mostra só o ficheiro e a linha onde encontra o problema, nunca o valor.',
    'I owned policies PS-05 and PS-06. No ready-made tool detected tax IDs or password hashes in the code (gitleaks misses them), so I wrote this job from scratch. It reports only the file and line, never the value.')

COD_CLINICA = bloco(r"""
/// <summary>
/// Insere um novo dono na base de dados.
/// </summary>
public static bool Inserir(string nif, string nome, string contacto)
{
    using (SqlConnection conn = new SqlConnection(connectionString))
    {
        conn.Open();

        string query = "INSERT INTO Donos (NIF, Nome, Contacto) VALUES (@NIF, @Nome, @Contacto)";

        using (SqlCommand cmd = new SqlCommand(query, conn))
        {
            cmd.Parameters.AddWithValue("@NIF", nif);
            cmd.Parameters.AddWithValue("@Nome", nome);
            cmd.Parameters.AddWithValue("@Contacto", contacto);

            cmd.ExecuteNonQuery();
        }
    }

    return true;
}
""", 'cs', 'DataLayer/Dono.cs', 'https://github.com/DanianeSouza/clinica-veterinaria-csharp/blob/main/DataLayer/Dono.cs',
    'Todas as escritas da DataLayer seguem este padrão: SQL com parâmetros (@NIF, @Nome…) em vez de texto concatenado, o que impede injeção de SQL. A ligação vem sempre de Ligacao.cs e é fechada pelo using.',
    'Every write in the DataLayer follows this pattern: parameterised SQL (@NIF, @Nome…) instead of concatenated text, which prevents SQL injection. The connection always comes from Ligacao.cs and is closed by the using block.')

# ---------------- projetos ----------------
PROJ = {}

PROJ['gamecat'] = dict(
    titulo='GameCat', og='gamecat-inicio.png',
    descricao='GameCat: catálogo de jogos em Laravel 13, com arquitetura em camadas, 2FA, passkeys e 312 testes automáticos.',
    h1='GameCat',
    lede=p('Catálogo de jogos para telemóvel, PC e consolas, com estúdios, editoras, lojas e avaliações da comunidade. Começou como trabalho da UC de Testes e Qualidade de Software e continuei-o sozinha até ser um produto completo.',
           'A catalogue of mobile, PC and console games, with studios, publishers, stores and community reviews. It began as coursework for Software Testing and Quality and I kept building it on my own into a complete product.').replace('<p ', '<p class="lede" '),
    factos=factos([('Ano', 'Year', '2026', '2026'), ('Papel', 'Role', 'Individual', 'Solo'),
                   ('Contexto', 'Context', 'Testes e Qualidade', 'Testing and Quality'), ('Stack', 'Stack', 'Laravel 13 · MySQL', 'Laravel 13 · MySQL')]),
    botoes=f'<a class="btn primary" href="https://github.com/DanianeSouza/GameCat">{GITHUB_ICON}{b("Ver o código", "See the code")}</a>',
    capa=f'''<figure class="case-cover" id="video"><button type="button" class="video" data-video="EpEHxcE96Xs" aria-label="Ver o vídeo de demonstração do GameCat">
      <img src="../assets/img/gamecat-inicio.png" width="800" height="500" alt="">
      <span class="play"><span>{PLAY}{b("Ver demonstração em vídeo", "Watch the demo video")}</span></span></button>
      <figcaption>{b("O vídeo abre aqui, a partir do YouTube.", "The video plays here, from YouTube.")}</figcaption></figure>''',
    secoes=[
        secao('O problema', 'The problem',
              p('A UC pedia uma aplicação Laravel com foco em qualidade, e a primeira versão era um CRM só de jogos Xbox. Depois da entrega quis transformá-la num catálogo útil a sério: todas as plataformas, uma comunidade a escrever avaliações e contas seguras, com testes que provassem que tudo funciona.',
                'The course asked for a Laravel app focused on quality, and the first version was an Xbox-only CRM. After handing it in I wanted to turn it into a genuinely useful catalogue: every platform, a community writing reviews and secure accounts, with tests proving it all works.')),
        secao('O que construí', 'What I built',
              ul([('<b>Catálogo real</b> importado da API RAWG, com capas guardadas no próprio servidor, filtros, comparador e pesquisa rápida com Ctrl+K.',
                   '<b>A real catalogue</b> imported from the RAWG API, with covers stored on its own server, filters, a comparison tool and quick search with Ctrl+K.'),
                  ('<b>Comunidade:</b> avaliações de 1 a 5 estrelas, respostas, favoritos, seguir estúdios e utilizadores, denúncias.',
                   '<b>Community:</b> 1–5 star reviews, replies, favourites, following studios and users, reports.'),
                  ('<b>Papéis:</b> visitante, utilizador, moderador e administrador, cada um com permissões próprias.',
                   '<b>Roles:</b> visitor, user, moderator and administrator, each with its own permissions.'),
                  ('<b>Contas:</b> registo com verificação de email, 2FA, passkeys e início de sessão com Google.',
                   '<b>Accounts:</b> sign-up with email verification, 2FA, passkeys and Google sign-in.'),
                  ('<b>API REST</b> com tokens que expiram e limite de 60 pedidos por minuto.',
                   '<b>REST API</b> with expiring tokens and a 60 requests per minute limit.')])
              + figura(diag_gamecat(), 'Cada pedido segue sempre o mesmo caminho. Só os Services (escrita) e as Queries (leitura) usam a base de dados.',
                       'Every request follows the same path. Only Services (writes) and Queries (reads) use the database.')),
        secao('Decisões técnicas', 'Technical decisions',
              ul([('<b>Escrita e leitura separadas.</b> Os Services alteram dados e as Queries só leem. Um teste automático falha se um controller tocar na base de dados.',
                   '<b>Writes and reads kept apart.</b> Services change data and Queries only read. An automated test fails if a controller touches the database.'),
                  ('<b>Gates em vez de Policies.</b> Uso o query builder em vez de Models Eloquent, e os Gates aceitam os objetos simples que ele devolve.',
                   '<b>Gates instead of Policies.</b> I use the query builder instead of Eloquent models, and Gates accept the plain objects it returns.'),
                  ('<b>Imagens no próprio servidor.</b> As visitas não dependem da RAWG estar disponível.',
                   '<b>Images on our own server.</b> Visits do not depend on RAWG being available.'),
                  ('<b>O administrador não mexe em palavras-passe alheias.</b> Cada pessoa trata dos seus dados; um administrador que soubesse a palavra-passe de alguém podia entrar na conta.',
                   '<b>Admins never touch other people\'s passwords.</b> Everyone manages their own data; an admin who knew someone\'s password could log into their account.'),
                  ('<b>Limites de pedidos:</b> 5 tentativas de início de sessão por minuto e 60 pedidos à API.',
                   '<b>Rate limits:</b> 5 login attempts per minute and 60 API requests.')])),
        secao('Qualidade', 'Quality',
              p('O projeto tem <strong>312 testes automáticos</strong>: testes PHPUnit para as regras e permissões, e testes Playwright no navegador para os percursos principais. Correm todos no GitHub Actions a cada alteração.',
                'The project has <strong>312 automated tests</strong>: PHPUnit tests for rules and permissions, and Playwright browser tests for the main flows. They all run on GitHub Actions on every change.')
              + f'<div class="shots" style="margin-top:var(--space-lg)"><div class="pair"><figure><img src="../assets/img/gamecat-jogo.png" width="800" height="500" alt="Ficha de um jogo no GameCat" loading="lazy"><figcaption>{b("Ficha do jogo", "Game page")}</figcaption></figure><figure><img src="../assets/img/gamecat-login.png" width="800" height="500" alt="Entrar no GameCat com passkey ou Google" loading="lazy"><figcaption>{b("Entrar com passkey ou Google", "Sign in with passkey or Google")}</figcaption></figure></div></div>'),
        secao('O código', 'The code', COD_GAMECAT),
        secao('O que pratiquei', 'What I practised',
              ul([('Organizar um projeto grande em camadas com regras que se verificam sozinhas.', 'Organising a large project in layers with rules that check themselves.'),
                  ('Escrever testes como parte do trabalho, não no fim.', 'Writing tests as part of the work, not at the end.'),
                  ('Pensar na segurança e na privacidade desde o primeiro formulário.', 'Thinking about security and privacy from the first form.')])),
    ],
)

PROJ['api-encomendas'] = dict(
    titulo='API de Encomendas', og='og.png',
    descricao='API de Encomendas: API REST em Node.js herdada, corrigida e protegida com seis políticas de segurança verificadas automaticamente.',
    h1=b('API de Encomendas', 'Orders API'),
    lede=p('Uma API REST em Node.js que a nossa equipa herdou de outro grupo, com várias falhas de segurança. Como team leader, organizei a equipa para encontrar os riscos, corrigi-los e garantir que não voltavam.',
           'A Node.js REST API our team inherited from another group, with several security flaws. As team leader, I organised the team to find the risks, fix them and make sure they would not come back.').replace('<p ', '<p class="lede" '),
    factos=factos([('Ano', 'Year', '2026', '2026'), ('Papel', 'Role', 'Team leader', 'Team leader'),
                   ('Equipa', 'Team', '5 pessoas', '5 people'), ('Stack', 'Stack', 'Node.js · Express', 'Node.js · Express')]),
    botoes=f'<a class="btn primary" href="https://github.com/DanianeSouza/API-Encomendas-Grupo-Indian-Lab">{GITHUB_ICON}{b("Ver o código", "See the code")}</a>',
    capa='',
    secoes=[
        secao('O problema', 'The problem',
              p('A API funcionava, mas não era segura. Entre outros problemas, havia:', 'The API worked, but it was not secure. Among other things, we found:')
              + ul([('o segredo dos tokens JWT escrito no código, o que permitia forjar tokens;', 'the JWT secret written in the code, which allowed forged tokens;'),
                    ('SQL montado por concatenação, aberto a injeção de SQL;', 'SQL built by string concatenation, open to SQL injection;'),
                    ('o perfil a devolver o hash da palavra-passe e o NIF;', 'the profile returning the password hash and tax ID;'),
                    ('utilizadores com dados pessoais escritos no código;', 'users with personal data written in the code;'),
                    ('uma dependência desatualizada (lodash 4.17.11) com falhas conhecidas;', 'an outdated dependency (lodash 4.17.11) with known flaws;'),
                    ('o ramo main a aceitar alterações diretas, sem revisão.', 'the main branch accepting direct changes, without review.')])),
        secao('Como foi feito', 'How we worked',
              p('O ponto de partida foi um <strong>modelo de ameaças</strong>: cada pessoa escreveu casos de abuso no formato "como atacante, quero X para conseguir Y". Eu escrevi os casos sobre forjar tokens JWT, injeção de SQL nas encomendas e nos utilizadores, dados pessoais no código e a dependência vulnerável.',
                'We started with a <strong>threat model</strong>: everyone wrote abuse cases in the format "as an attacker, I want X to achieve Y". I wrote the cases on forging JWT tokens, SQL injection in orders and users, personal data in the code and the vulnerable dependency.')
              + p('Escolhemos seis ameaças e escrevemos uma política para cada uma (PS-01 a PS-06). A regra foi simples: cada política tem de ser verificável por um comando.',
                  'We picked six threats and wrote a policy for each (PS-01 to PS-06). The rule was simple: every policy must be checkable by one command.')
              + figura(diag_api(), 'Uma alteração só chega à main depois de passar os seis jobs de segurança e a revisão de um dono do código.',
                       'A change only reaches main after passing the six security jobs and a review by a code owner.')),
        secao('Decisões técnicas', 'Technical decisions',
              ul([('<b>Segredos fora do código.</b> A aplicação não arranca sem a variável JWT_SECRET; os valores antigos saíram do histórico do Git e foram trocados.',
                   '<b>Secrets out of the code.</b> The app will not start without the JWT_SECRET variable; old values were removed from Git history and rotated.'),
                  ('<b>Verificação automática, não confiança.</b> gitleaks procura segredos, semgrep procura SQL concatenado, npm audit verifica dependências e testes próprios confirmam o início de sessão e o perfil.',
                   '<b>Automated checks, not trust.</b> gitleaks looks for secrets, semgrep for concatenated SQL, npm audit checks dependencies and our own tests verify login and profile.'),
                  ('<b>Main protegida sem exceções.</b> Só aceita pull requests aprovados e com os testes a passar, também para administradores.',
                   '<b>Protected main, no exceptions.</b> Only approved pull requests with passing tests, administrators included.'),
                  ('<b>Falhas visíveis.</b> Os jobs que ainda falham mostram problemas herdados por corrigir, em vez de os esconder.',
                   '<b>Visible failures.</b> Jobs that still fail show inherited problems yet to fix, instead of hiding them.')])),
        secao('O código', 'The code', COD_API),
        secao('O que pratiquei', 'What I practised',
              ul([('Pensar como um atacante antes de escrever a correção.', 'Thinking like an attacker before writing the fix.'),
                  ('Transformar regras de segurança em verificações automáticas.', 'Turning security rules into automated checks.'),
                  ('Liderar uma equipa de 5: dividir o trabalho e acompanhar cada política até ao fim.', 'Leading a team of 5: splitting the work and following each policy through.')])),
    ],
)

PROJ['clinica-veterinaria'] = dict(
    titulo='Clínica Veterinária', og='og.png',
    descricao='Clínica Veterinária: aplicação de secretária em C# / .NET 10 com Windows Forms, SQL Server e arquitetura de 3 camadas.',
    h1=b('Clínica Veterinária', 'Vet Clinic'),
    lede=p('Aplicação de secretária para a receção de uma clínica veterinária: donos, animais com fotografia, consultas, observações clínicas e estatísticas. Fui team leader de uma equipa de 4.',
           'Desktop application for a vet clinic\'s front desk: owners, animals with photos, appointments, clinical notes and statistics. I led a team of 4.').replace('<p ', '<p class="lede" '),
    factos=factos([('Ano', 'Year', '2026', '2026'), ('Papel', 'Role', 'Team leader', 'Team leader'),
                   ('Equipa', 'Team', '4 pessoas', '4 people'), ('Stack', 'Stack', 'C# · .NET 10', 'C# · .NET 10')]),
    botoes=f'<a class="btn primary" href="https://github.com/DanianeSouza/clinica-veterinaria-csharp">{GITHUB_ICON}{b("Ver o código", "See the code")}</a>',
    capa=f'<figure class="case-cover"><img src="../assets/img/animais.png" width="637" height="542" alt="Ecrã de gestão de animais com fotografia" style="max-width:720px"><figcaption>{b("Gestão de animais, com a fotografia guardada na base de dados.", "Animal records, with the photo stored in the database.")}</figcaption></figure>',
    secoes=[
        secao('O problema', 'The problem',
              p('A receção de uma clínica precisa de registar donos e animais, marcar consultas, anotar observações e saber como está a atividade. Tudo isto com dados corretos: um NIF mal escrito ou um dono apagado com animais associados estragam o histórico.',
                'A clinic\'s front desk needs to register owners and animals, book appointments, write notes and see how activity is going. All with correct data: a mistyped tax ID or an owner deleted with animals still linked breaks the history.')),
        secao('O que construímos', 'What we built',
              ul([('<b>Donos:</b> criar, consultar, editar e remover, com validação do NIF e do contacto (9 dígitos).', '<b>Owners:</b> create, view, edit and remove, with tax ID and phone validation (9 digits).'),
                  ('<b>Animais:</b> espécie, raça, peso, dono e fotografia guardada na base de dados.', '<b>Animals:</b> species, breed, weight, owner and a photo stored in the database.'),
                  ('<b>Consultas e observações:</b> histórico por animal, com data, motivo, valor e notas clínicas.', '<b>Appointments and notes:</b> history per animal, with date, reason, price and clinical notes.'),
                  ('<b>Estatísticas:</b> total faturado, animal com mais consultas e espécie mais frequente.', '<b>Statistics:</b> total billed, animal with the most appointments and most common species.')])
              + figura(diag_clinica(), 'Cada camada só conhece a que está imediatamente abaixo. Só a DataLayer fala com o SQL Server.',
                       'Each layer only knows the one directly below. Only the DataLayer talks to SQL Server.')),
        secao('Decisões técnicas', 'Technical decisions',
              ul([('<b>Regras também na base de dados.</b> CHECK de 9 dígitos no NIF e no contacto, peso maior que zero e valor não negativo.', '<b>Rules in the database too.</b> CHECK constraints for 9-digit tax ID and phone, weight above zero and non-negative price.'),
                  ('<b>Não se apaga um dono com animais.</b> A chave estrangeira impede-o; já apagar um animal apaga em cascata as suas consultas e observações.', '<b>An owner with animals cannot be deleted.</b> The foreign key prevents it; deleting an animal cascades to its appointments and notes.'),
                  ('<b>Queries parametrizadas</b> e uma única ligação à base de dados, em Ligacao.cs.', '<b>Parameterised queries</b> and a single database connection, in Ligacao.cs.'),
                  ('<b>Estatísticas em C#,</b> na camada de negócio, a partir das listas que a camada de dados devolve.', '<b>Statistics in C#,</b> in the business layer, from the lists the data layer returns.')])
              + f'<div class="shots" style="margin-top:var(--space-lg)"><div class="pair"><figure><img src="../assets/img/consultas.png" width="648" height="482" alt="Ecrã de consultas" loading="lazy"><figcaption>{b("Consultas", "Appointments")}</figcaption></figure><figure><img src="../assets/img/estatisticas.png" width="506" height="373" alt="Ecrã de estatísticas" loading="lazy"><figcaption>{b("Estatísticas", "Statistics")}</figcaption></figure></div></div>'),
        secao('O meu papel', 'My role',
              p('Como team leader, distribuí as tarefas pela equipa, mantive o plano de entregas e garanti que as três camadas ficavam separadas como combinado.',
                'As team leader, I split the tasks across the team, kept the delivery plan on track and made sure the three layers stayed separate as agreed.')),
        secao('O código', 'The code', COD_CLINICA),
        secao('O que pratiquei', 'What I practised',
              ul([('Separar a interface, as regras e o acesso a dados.', 'Separating interface, rules and data access.'),
                  ('Desenhar a base de dados para proteger a integridade dos dados.', 'Designing the database to protect data integrity.'),
                  ('Coordenar o trabalho de uma equipa com prazos.', 'Coordinating a team\'s work against deadlines.')])),
    ],
)

NOMES = {'gamecat': ('GameCat', 'GameCat'), 'api-encomendas': ('API de Encomendas', 'Orders API'),
         'clinica-veterinaria': ('Clínica Veterinária', 'Vet Clinic')}

for slug, d in PROJ.items():
    outros = ''.join(
        f'<a href="{o}.html"><small>{b("Outro projeto", "Another project")}</small><b>{b(*NOMES[o])}</b></a>'
        for o in PROJ if o != slug)
    html = MODELO.format(
        titulo=d['titulo'], descricao=d['descricao'], og=d['og'], h1=d['h1'], lede=d['lede'],
        factos=d['factos'], botoes=d['botoes'], capa=d['capa'], secoes=''.join(d['secoes']), outros=outros,
        seta=SETA, voltar=b('Todos os projetos', 'All projects'),
        nav_proj=b('Projetos', 'Projects'), nav_sobre=b('Sobre mim', 'About'),
        nav_comp=b('Competências', 'Skills'), nav_cont=b('Contacto', 'Contact'),
        rodape=b('Feito à mão em HTML e CSS', 'Handmade in HTML and CSS'))
    (OUT / f'{slug}.html').write_text(html, encoding='utf-8')
    print('ok', slug)
