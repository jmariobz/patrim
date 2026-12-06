# PaTriM

**Patrimônio Municipal**

Sistema para controlar os bens permanentes de um órgão público municipal: tombamento, etiquetas com QR Code, termos de responsabilidade e de transferência, inventário, baixa, depreciação e livro de registro. É um arquivo HTML só. Abre no navegador, funciona sem internet, não precisa de servidor nem de instalação e não tem custo.

É **white label**: na primeira vez que abre, o sistema pede o órgão, o município, o prefixo do tombo e a lista de unidades. Logotipos, CNPJ e encarregado de dados entram em Ajustes. O mesmo arquivo serve para qualquer secretaria.

![Lista de bens com valor contábil e alertas](docs/img/bens.png)

## O que o sistema faz

- **Tombamento**: número gerado na sequência (ex.: `PAT-2026-00001`), que nunca se repete, nem de bem excluído. Cadastro em lote para itens iguais da mesma remessa.
- **Registro analítico completo**: marca, modelo, nº de série, documento de origem, fornecedor ou doador, data de incorporação, valor, conta contábil, unidade, setor e responsável pela guarda (Lei 4.320/1964, art. 94).
- **Depreciação**: cotas constantes mês a mês até o valor residual, com vida útil e valor residual de referência por conta contábil (PCASP 1.2.3.1.1). Reavaliação registrada com processo ou laudo.
- **Etiquetas com QR Code**: folha A4 de 24 adesivos em PDF gerado pelo próprio sistema, na medida certa. Um leitor de QR Code USB abre a ficha do bem.
- **Termos**: responsabilidade, transferência e inventário, com valor dos itens, numeração própria, reimpressão e anulação.
- **Inventário**: folha de conferência com assinatura da comissão e registro do resultado. Bem não encontrado vai para "Não localizado" até ser achado ou baixado.
- **Baixa**: só por processo, com motivo e classificação do bem inservível (ocioso, recuperável, antieconômico, irrecuperável).
- **Livro de Registro de Bens Patrimoniais**: capa, termo de abertura, folhas numeradas e termo de encerramento, para imprimir e encadernar.
- **Resumo para a contabilidade**: totais por conta contábil (valor base, depreciação acumulada, valor líquido) e baixas do ano, para conciliar com o balanço.
- **Histórico e registro de alterações**: cada bem guarda as movimentações; o sistema registra quem fez o quê, sem permitir edição.

| Primeira configuração | Ficha do bem | Etiquetas |
|---|---|---|
| ![Primeira configuração](docs/img/primeira-configuracao.png) | ![Ficha do bem](docs/img/ficha.png) | ![Etiquetas](docs/img/etiquetas.png) |

| Termo de responsabilidade | Inventário | Livro de registro |
|---|---|---|
| ![Termo](docs/img/termo.png) | ![Inventário](docs/img/inventario.png) | ![Livro](docs/img/livro.png) |

## Segurança e LGPD

| Medida | Como funciona |
|---|---|
| Sem credenciais no código | Não há URL, chave, usuário nem senha no arquivo. Nada do órgão vem pronto: tudo é configurado na primeira abertura. |
| Dados só no computador | Banco interno do navegador (IndexedDB). Nada é enviado para a internet. Não usa `localStorage` nem cookie. |
| Backup com senha | AES-256-GCM com chave derivada da senha (PBKDF2-SHA-256, 600 mil iterações). A senha nunca é gravada. O backup automático em pasta só funciona com senha. |
| Minimização | Só nome, cargo e lotação dos responsáveis. Sem CPF, endereço ou telefone. |
| Transparência | Aviso de privacidade com controlador, finalidade, base legal (art. 7º, II, e art. 23), retenção e encarregado. Nota da LGPD no rodapé dos termos. |
| Direitos do titular | Relatório com tudo o que o sistema guarda sobre uma pessoa (art. 18). |
| Registro das operações | Registro de alterações só de acréscimo, exportável (art. 37). |
| Uma aba por vez | Web Locks API impede duas abas gravando por cima uma da outra. |

Detalhes em [docs/LGPD.md](docs/LGPD.md). Base normativa do patrimônio em [docs/NORMAS.md](docs/NORMAS.md).

![Aviso de privacidade](docs/img/privacidade.png)

## Começo rápido

1. Baixe o `index.html` (ou o repositório inteiro) e guarde numa pasta do computador do setor de patrimônio.
2. Abra o arquivo no **Google Chrome** ou no **Microsoft Edge** (dois cliques).
3. Preencha a primeira configuração: órgão, município, prefixo do tombo e unidades (pode colar a lista do CNES).
4. Em **Ajustes e backup**, coloque os logotipos, o encarregado de dados, defina a **senha dos backups** e ligue o **backup automático em pasta** (OneDrive, pendrive ou pasta da rede).
5. Cadastre os responsáveis e comece a tombar.

O passo a passo completo está em [docs/IMPLANTACAO.md](docs/IMPLANTACAO.md).

## Estrutura

```
index.html            o sistema inteiro: HTML, CSS, JavaScript, fonte e gerador de QR Code
docs/IMPLANTACAO.md   como colocar em uso, backup e troca de computador
docs/LGPD.md          o que o sistema faz e o que cabe ao órgão
docs/NORMAS.md        base legal do controle patrimonial
docs/img/             capturas de tela com dados fictícios
tests/e2e.py          teste de ponta a ponta no Chrome (52 verificações)
tests/capturas.py     gera as imagens de docs/img
```

## Testes

Precisam de Python 3 com Playwright.

```bash
pip install playwright && python3 -m playwright install chromium
python3 tests/e2e.py        # o sistema inteiro num navegador de verdade
python3 tests/capturas.py   # atualiza as imagens do README
```

Os testes usam só dados fictícios. Para usar o Chrome instalado no computador, defina `CHROME=/caminho/do/chrome`.

## Contribuir

Veja [CONTRIBUTING.md](CONTRIBUTING.md). Falhas de segurança devem ser relatadas como descrito em [SECURITY.md](SECURITY.md), nunca em issue pública.

## Origem

O PaTriM foi criado por José Mário Bezerra de Menezes Neto para a Secretaria Municipal de Saúde de Passagem Franca (MA) e aberto para que outros municípios possam usar e melhorar. Faz parte da mesma família do [CEFarM](https://github.com/jmariobz/cefarm), do [PeDiM](https://github.com/jmariobz/pedim), do [RiFaM](https://github.com/jmariobz/rifam), do [PoEM](https://github.com/jmariobz/poem) e do [VacIM](https://github.com/jmariobz/vacim).

## Licença

[MIT](LICENSE). Use, adapte e redistribua livremente, mantendo o aviso de copyright. A fonte [Inter](https://github.com/rsms/inter), embutida no arquivo, é distribuída sob a SIL Open Font License 1.1. O gerador de QR Code é implementação própria, sem dependências.

O uso do sistema não transfere a responsabilidade pelo tratamento de dados: cada órgão que o adota é o controlador dos dados que registra e responde pelo cumprimento da LGPD. A tabela de vida útil é uma referência; confirme com a contabilidade do município.
