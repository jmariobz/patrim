# Segurança

O PaTriM guarda dados de servidores públicos e o registro do patrimônio de um órgão. Se encontrar uma falha de segurança, **não abra uma issue pública**.

Use o botão **Report a vulnerability** na aba **Security** deste repositório (relato privado do GitHub). Descreva o problema, como reproduzir e o impacto que você enxerga. A resposta inicial vem em até 7 dias.

## Escopo

- Backups que possam ser abertos sem a senha, ou senha gravada em algum lugar.
- Dados gravados fora do IndexedDB (localStorage, cookies, arquivos sem cifra).
- Injeção de código (XSS) a partir de dados cadastrados ou de um backup importado.
- Formas de alterar ou apagar o registro de alterações pela tela.
- Reaproveitamento de número de tombo.

## Fora do escopo

- Acesso de quem já usa o computador e o navegador onde o sistema está. O sistema não tem login: o controle de acesso é a conta de usuário do sistema operacional. Isso está documentado em [docs/LGPD.md](docs/LGPD.md).
- Falhas de uma implantação causadas pela configuração do próprio órgão (computador compartilhado sem senha, backups sem senha guardados em local público).
