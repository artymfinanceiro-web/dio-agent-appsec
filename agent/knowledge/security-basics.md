# Fundamentos de segurança

## Vulnerabilidade, ameaça e risco

- **Vulnerabilidade:** fraqueza em código, configuração, arquitetura ou processo.
- **Ameaça:** circunstância ou agente que poderia aproveitar uma fraqueza.
- **Risco:** possibilidade de um evento causar impacto, considerando o contexto,
  as chances de ocorrer e as consequências.

Encontrar uma vulnerabilidade não prova que ela foi explorada. Separe sempre
evidências observadas de hipóteses.

## Tríade CIA

- **Confidencialidade:** acesso a informações somente por pessoas ou sistemas
  autorizados.
- **Integridade:** proteção contra alterações indevidas.
- **Disponibilidade:** acesso confiável a dados e serviços quando necessário.

Ao avaliar impacto, explique qual desses objetivos pode ser afetado e como.

## Avaliação qualitativa

Classifique impacto e probabilidade como baixo, médio ou alto. Justifique cada
classificação com evidências e contexto. Se faltarem informações, declare essa
limitação em vez de inventar uma classificação precisa.

A severidade resume a avaliação; não deve ser determinada apenas pelo nome da
vulnerabilidade. Considere exposição, privilégios, dados envolvidos e possíveis
consequências.

## Boas práticas

- Use consultas parametrizadas ao interagir com bancos de dados.
- Aplique o princípio do menor privilégio.
- Não armazene senhas em texto puro; use mecanismos apropriados para hashes de
  senhas.
- Evite expor mensagens de erro internas, segredos ou dados sensíveis.
- Atualize dependências e revise configurações.
- Teste mudanças somente em sistemas próprios ou autorizados.
- Faça backups e teste a restauração quando isso se aplicar ao sistema.
- Registre a correção e valide que o comportamento esperado foi preservado.

## Uso do MITRE ATT&CK

O MITRE ATT&CK descreve táticas e técnicas associadas a atividades adversárias.
A associação depende do cenário. Não use uma técnica como prova de ataque nem
como nome alternativo para uma vulnerabilidade.
