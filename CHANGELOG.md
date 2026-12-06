# Histórico de versões

O formato segue [Keep a Changelog](https://keepachangelog.com/pt-BR/1.1.0/) e as versões seguem [Versionamento Semântico](https://semver.org/lang/pt-BR/).

## [1.0.0] - 2026-12-06

Primeira versão pública, a partir do sistema em uso na Secretaria Municipal de Saúde de Passagem Franca (MA) desde novembro de 2026.

### Funcionalidades
- Tombamento com numeração sequencial que nunca reaproveita número, cadastro em lote e travamento do número depois da etiqueta colada ou do termo emitido.
- Registro analítico com marca, modelo, nº de série, fornecedor ou doador, documento de origem, valor e conta contábil.
- Depreciação por cotas constantes, reavaliação com documento e valor contábil líquido na ficha, na planilha e no resumo contábil.
- Etiquetas A4 com QR Code em PDF gerado pelo sistema, com ajuste de grade para outras folhas adesivas.
- Termos de responsabilidade e de transferência com valores, inventário com comissão e registro do resultado da conferência.
- Baixa por processo, com motivo e classificação do bem inservível.
- Livro de Registro de Bens Patrimoniais com termos de abertura e encerramento.
- Resumo por conta contábil para a contabilidade.
- Exportação para planilha (CSV) e registro de alterações.

### White label
- Primeira configuração guiada: órgão, sigla, prefeitura, município, CNPJ, prefixo do tombo e unidades.
- Importação de unidades por lista, com tipo sugerido pelo nome e CNES.
- Logotipos, setor emitente, endereço e encarregado de dados em Ajustes.

### Segurança e LGPD
- Nenhuma credencial nem dado do órgão no código.
- Dados só no IndexedDB; nenhum uso de `localStorage`.
- Backups cifrados com AES-256-GCM e senha que nunca é gravada; backup automático em pasta só com senha.
- Aviso de privacidade, nota nos termos, relatório do titular e aviso antes de exportar dados pessoais.
- Trava de aba única pela Web Locks API.

### Testes
- Teste de ponta a ponta no Chrome com dados fictícios (52 verificações).
