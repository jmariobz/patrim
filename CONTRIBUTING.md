# Como contribuir com o PaTriM

Contribuições são bem-vindas, principalmente de quem cuida de patrimônio no dia a dia: setores de patrimônio, almoxarifado, contabilidade e controle interno.

## Antes de começar

- Para mudanças grandes, abra uma issue explicando a ideia.
- Nunca inclua dados reais (nomes de servidores, backups, planilhas, capturas de tela de implantações) em issues, commits ou imagens. Use dados fictícios, como os de `tests/capturas.py`.
- Mudanças em regras contábeis ou patrimoniais (depreciação, classificação, baixa) precisam citar a norma que motivou.

## Princípios do projeto

1. **Um arquivo só e sem build.** O `index.html` precisa continuar abrindo com dois cliques, sem internet.
2. **Nada do órgão no código.** Órgão, logotipos, unidades e pessoas vêm da configuração e do banco.
3. **Sem `localStorage` e sem dependências externas.** Dados só no IndexedDB; nenhum script de terceiros.
4. **O documento impresso é o produto.** Termos, etiquetas e livro têm de sair certos no papel. Teste a impressão.
5. **Português do Brasil** nos textos da tela, nos comentários e na documentação.

## Testes

```bash
pip install playwright && python3 -m playwright install chromium
python3 tests/e2e.py
```

Mudou um fluxo da tela? Acrescente verificações em `tests/e2e.py`. Para atualizar as imagens do README: `python3 tests/capturas.py`.

## Pull request

- Descreva o problema que resolve e como testou.
- Mantenha o PR focado em um assunto.
- Ao contribuir, você concorda em licenciar sua contribuição sob a licença MIT do projeto.
