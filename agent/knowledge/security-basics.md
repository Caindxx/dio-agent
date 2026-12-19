# Conceitos Basicos de Seguranca

Referencia curta para apoiar as analises do agente.

## Vulnerabilidade, Ameaca e Risco
- **Vulnerabilidade:** falha ou brecha em codigo, configuracao ou processo que pode ser explorada (ex.: SQL Injection por concatenar string).
- **Ameaca:** qualquer coisa ou ator capaz de explorar uma vulnerabilidade (ex.: atacante externo, malware, erro humano).
- **Risco:** combinacao da probabilidade de uma ameaca explorar a falha com o impacto que isso causaria.

## Triade CIA
- **Confidencialidade:** garantir que so quem tem permissao acesse os dados.
- **Integridade:** garantir que os dados nao sejam alterados sem autorizacao.
- **Disponibilidade:** garantir que o sistema e os dados continuem acessiveis quando precisarem ser usados.

## Boas Praticas Defensivas
- Usar consultas parametrizadas (*prepared statements*) para evitar SQL Injection.
- Aplicar menor privilegio em contas de usuario e banco de dados.
- Nao expor servicos internos diretamente na internet sem necessidade (usar firewall, VPN ou proxy).
- Manter sistema operacional, bibliotecas e servicos atualizados.
- Manter logs e backups fora da rede principal para resposta a incidentes.
