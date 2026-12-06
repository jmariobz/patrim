# Implantação

Passo a passo para um órgão começar a usar o PaTriM.

## Como funciona

O PaTriM é um arquivo HTML que roda no navegador e guarda os dados no próprio computador (IndexedDB). Não há servidor, conta nem mensalidade. Cada órgão tem a própria cópia e é o controlador dos próprios dados perante a LGPD.

Navegadores: Google Chrome ou Microsoft Edge atualizados. O backup automático em pasta usa um recurso que só existe neles.

## 1. Escolher o computador

Use o computador do setor de patrimônio, com conta de usuário do Windows protegida por senha. Os dados ficam no perfil do navegador dessa conta: outro usuário ou outro navegador não enxergam os mesmos dados.

## 2. Guardar o arquivo

Baixe o `index.html` e guarde numa pasta fixa (por exemplo, `Documentos\PaTriM`). Crie um atalho na área de trabalho. Abra sempre o mesmo arquivo, no mesmo navegador.

## 3. Primeira configuração

Na primeira abertura, informe:

- órgão, sigla, prefeitura, município/UF e CNPJ;
- prefixo do tombo (ex.: `PAT`, `SEMUS`, `SEMED`). O número sai como `PREFIXO-ANO-00001`;
- unidades, uma por linha, no formato `nome; CNES`. Dá para colar a lista do relatório de estabelecimentos do CNES.

Tudo pode ser mudado depois em **Ajustes e backup** e em **Unidades e pessoas**.

## 4. Ajustes

Em **Ajustes e backup**:

1. Carregue os logotipos da prefeitura (esquerda) e do órgão (direita). O do órgão também sai nas etiquetas.
2. Informe o encarregado de dados do município (nome e contato institucional).
3. Defina a **senha dos backups** e guarde-a fora do computador. Sem ela, os backups não abrem.
4. Ligue o **backup automático em pasta**, de preferência numa pasta do OneDrive, da rede ou num pendrive. O sistema grava um arquivo cifrado por dia e mantém os 60 mais recentes.

## 5. Uso no dia a dia

1. **Bens › Novo bem**: cadastre cada equipamento recebido, com valor e conta contábil.
2. **Adesivos**: baixe o PDF e imprima em "Tamanho real" (100%) na folha adesiva A4 de 24 etiquetas (63,5 × 33,9 mm). Faça um teste em papel comum antes.
3. **Termos**: emita o termo de responsabilidade em duas vias para quem recebe os bens. Para mudar bens de unidade, use o termo de transferência.
4. **Inventário**: uma vez por ano, ou quando trocar o responsável, imprima a folha da unidade, confira com a comissão e registre o resultado.
5. **Resumo para a contabilidade**: no fim do mês, para conciliar com o balanço.
6. **Livro**: ao fechar o exercício, imprima, colha as assinaturas e arquive.

## Trocar de computador

1. No computador antigo, **Baixar backup agora**.
2. No novo, abra o `index.html`, clique em **Tenho um backup** na primeira configuração e escolha o arquivo. Digite a senha dos backups.
3. Defina a senha e ligue o backup automático de novo nesse computador.

## Se algo der errado

- **"Não está gravando"**: o navegador está em modo anônimo ou sem espaço. Baixe o backup na hora e abra o sistema numa janela normal.
- **"O sistema já está aberto"**: há outra aba aberta. Feche-a e clique em "tentar de novo".
- **Apaguei algo por engano**: em Ajustes há as cópias automáticas dos últimos 7 dias, que podem ser restauradas.
