# Muse Image em lote — Como Assim?

Script para gerar as imagens das cenas em lote com o **Muse Image 2.0** pela
Meta Model API, salvando os arquivos nomeados para entrar no Remotion.
Python 3.10+, **sem nenhuma dependência** para instalar.

## Antes de tudo: chave e billing

1. Crie a chave em [dev.meta.ai](https://dev.meta.ai) (Meta Model API) e
   confirme que o **billing pay-as-you-go está ativo** — é a parte que retornou
   o erro 402 no OpenBot. Assinatura do Muse/Muse Code não é a mesma
   coisa que crédito de API.
2. Defina a chave **só no ambiente da sua máquina**. Nunca cole a chave no
   chat, no código ou no manifesto.

Windows (PowerShell, vale para a janela atual):

```powershell
$env:MODEL_API_KEY = "sua-chave-aqui"
```

macOS/Linux:

```bash
export MODEL_API_KEY="sua-chave-aqui"
```

Custo publicado em 21/12/2026: **US$ 0,01 por imagem retornada**
(100 imagens = US$ 1). Confira o preço atual em
<https://dev.meta.ai/docs/pricing-rate-limits>.

## Uso

Copie `cenas.exemplo.json` para o manifesto do episódio (ex.:
`formigas.json`), troque os prompts e rode:

```bash
# 1. Valida tudo e mostra o custo estimado, sem gastar nada
python gerar_lote.py formigas.json --dry-run

# 2. Teste pequeno: uma cena só, antes do lote inteiro
python gerar_lote.py formigas.json --only cena-01-gancho

# 3. Lote completo, salvando direto na pasta que o Remotion lê
python gerar_lote.py formigas.json --out public/cenas/formigas
```

O script mostra o total estimado e pede confirmação antes de gastar
(`--yes` pula a pergunta, para automação).

### O que ele faz por você

- **Retoma de onde parou**: variante que já existe na pasta é pulada; se cair
  no meio, rode de novo e ele gera só o que falta. `--force` regenera tudo.
- **Concorrência controlada** (`--concurrency 3` por padrão) com retry e
  backoff em 429/erro transitório. Erro de política de conteúdo não repete:
  revise o prompt.
- **Relatório de custo**: `relatorio.json`, `resumo.csv` e `historico.jsonl`
  na pasta de saída, com custo por cena — fecha a conta por vídeo.
- **Escrita atômica**: nunca deixa imagem pela metade na pasta.

## Manifesto

```json
{
  "defaults": {
    "size": "1080x1920",
    "n": 2,
    "output_format": "webp",
    "style_prefix": "Prompt travado da bíblia visual…",
    "references": []
  },
  "scenes": [
    { "id": "cena-01-gancho", "prompt": "…", "n": 3 },
    { "id": "cena-02-longo", "prompt": "…", "size": "1920x1080", "n": 1 }
  ]
}
```

- `id` vira o nome do arquivo: `cena-01-gancho__v01.webp`, `__v02`, …
- `n` = variantes do mesmo prompt por chamada (1 a 10). Cenas diferentes são
  chamadas diferentes — é assim que o lote inteiro sai.
- `size` em pixels: `1080x1920` (Shorts/TikTok), `1920x1080` (longo 16:9).
- `style_prefix`/`style_suffix` entram em todas as cenas; cada cena pode
  sobrescrever. É o lugar do prompt travado da bíblia visual.
- `"enabled": false` tira a cena do lote sem apagar do manifesto.

## Consistência com imagens de referência

Para manter mascote/estilo entre cenas, passe referências (até 10) e cite
cada uma no prompt como `@Image1`, `@Image2`…:

```json
{
  "id": "cena-04-mascote",
  "prompt": "O personagem de @Image1 no cenário de @Image2, olhando para a câmera, surpreso.",
  "references": ["refs/mascote.png", "refs/cenario-nanquim.png"],
  "n": 2
}
```

Caminhos são relativos ao manifesto. Também aceita URL pública e
`file:<file_id>` de arquivo já enviado à API. Com referências, o script usa o
endpoint de edição/combinação; sem, o de geração. Referências em `defaults`
valem para todas as cenas.

> Teste de consistência recomendado antes de fechar o fornecedor: gere a
> mesma cena 3–4 vezes com as referências da bíblia visual e compare desvio
> de estilo/personagem. Custa centavos e decide com evidência.

## Erros comuns

| Erro | O que significa |
| --- | --- |
| `401` | Chave inválida ou não definida no ambiente. |
| `402` / billing | Billing pay-as-you-go inativo na conta do dev.meta.ai. |
| `400 content_policy_violation` | Prompt/referência barrado. Revise o texto; não adianta repetir. |
| `429` | Rate limit. O script já espera e repete; se persistir, baixe `--concurrency`. |

## Testes

```bash
python -m unittest discover -s tests -v
```

Os testes usam um cliente falso: nenhuma chamada real, nenhum custo.
