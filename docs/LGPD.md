# LGPD

O PaTriM trata poucos dados pessoais: os dos servidores que respondem pela guarda dos bens. Este documento separa o que o sistema faz do que cabe a cada órgão.

## Papéis

- **Controlador**: o órgão que usa o PaTriM. É ele que decide sobre o tratamento e responde pela LGPD.
- **Operador**: não há. Os dados ficam no computador do órgão; nenhum serviço de terceiros os recebe.
- **Autor do software**: não tem acesso a nenhuma instalação nem aos dados registrados.

## Base legal

Cumprimento de obrigação legal (art. 7º, II), que vem dos arts. 94 a 96 da Lei 4.320/1964, e tratamento pelo poder público para atender sua finalidade pública (art. 23). Não depende de consentimento.

## Dados tratados

| Titular | Dados | Onde aparecem |
|---|---|---|
| Responsável pela guarda | nome, cargo, unidade de lotação | cadastro, ficha do bem, termos, planilha |
| Quem entrega, recebe ou confere | nome e cargo digitados no documento | termos emitidos, inventários |
| Usuário do sistema | ações registradas, sem identificação individual | registro de alterações |

O sistema não pede CPF, endereço, telefone, e-mail pessoal ou dado de saúde.

## O que o sistema faz

- guarda os dados só no IndexedDB do navegador, sem `localStorage`, cookie ou envio para a internet;
- cifra os backups com AES-256-GCM; a senha nunca é gravada e o backup automático em pasta não funciona sem ela;
- mostra o aviso de privacidade, a partir do que o órgão configurar, e inclui nota da LGPD no rodapé dos termos;
- gera o relatório do titular (art. 18), com cadastro, bens sob guarda, documentos em que o nome aparece e quantidade de registros que o citam;
- avisa antes de exportar planilhas com nomes;
- mantém o registro de alterações só de acréscimo (art. 37);
- mantém o nome nos termos depois que a pessoa sai do cadastro, porque são documentos oficiais (art. 16, I).

## Limites conhecidos

- **Não há login.** Quem usa o computador usa o sistema. Proteja a conta do sistema operacional com senha e bloqueie a tela ao sair.
- **Os dados no navegador não são cifrados.** Em alguns navegadores, páginas abertas a partir de arquivos locais compartilham o mesmo espaço de armazenamento. Não abra arquivos HTML de origem desconhecida nesse computador.
- **Planilhas CSV saem sem senha.** Envie só a quem precisa, por canal institucional.

## Lista de verificação para quem implanta

- [ ] Nomear e divulgar o encarregado de dados (art. 41) e informá-lo em Ajustes
- [ ] Definir a senha dos backups e quem a guarda
- [ ] Ligar o backup automático em pasta com acesso restrito
- [ ] Usar o sistema numa conta de usuário com senha, só da equipe de patrimônio
- [ ] Definir a retenção conforme a tabela de temporalidade de documentos adotada pelo município
- [ ] Revisar periodicamente quem está cadastrado como responsável
