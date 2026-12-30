# Fonte do site

Aqui fica o que gera a pasta `site/`: as páginas e as partes (`src/`), o estilo e o comportamento
(`src/styles.css`, `src/app.js`), as fontes e imagens (`assets/`), o montador (`build.py`) e os testes.

## Para mexer no site

    sh fonte/restaurar.sh            # monta a bancada em /tmp/site
    python3 /tmp/site/build.py       # gera /tmp/site/dist/site
    python3 /tmp/site/test_all.py    # confere links, WhatsApp, formulário, ferramentas, celular e contagem
    python3 /tmp/site/test_tour.py   # confere o vídeo

Depois de testar: copiar `/tmp/site/dist/site` para `site/`, copiar o que mudou de `/tmp/site` de volta
para `fonte/`, e enviar para a branch `main`. O servidor publica sozinho em até 2 minutos.

Os testes precisam do Python com Playwright e do Google Chrome em `/usr/bin/google-chrome`.

## Onde fica cada coisa

- Número do WhatsApp dos botões: `build.py`, linha `WA=`.
- Preços e planos: `src/partes/planos.html` e a resposta "Quanto custa?" em `build.py`.
- Faixa de lançamento no topo: `src/partes/aviso.html`.
- Dúvidas frequentes: lista `FAQ` em `build.py`.
- Imagem que aparece quando o link é enviado: `assets/img/capa.jpg`, desenhada em `og/capa.html`.
- Vídeos: são dois, no mesmo player. O 01 (`abertura-*`) é para quem vai abrir ou regularizar a empresa; o 02 (`filme-*`) é para quem já tem empresa. Desde 30/12/2026 são os filmes sem apresentador, com capa de logo e título (os dois primeiros segundos de cada filme). O botão de assistir fica embaixo para não cobrir a capa. Os arquivos prontos, as capas e as legendas ficam em `site/assets/video/`. As partes e os tempos ficam em `src/partes/_tour.html`. Links diretos: `/#video-1` e `/#video-2`. O passeio antigo pela plataforma saiu do ar em 28/12/2026 e continua no histórico do repositório; `video/tour.py` guarda como ele foi cortado.
